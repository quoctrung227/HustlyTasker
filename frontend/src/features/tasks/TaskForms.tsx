import { useEffect, useId, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { Alert, Button, Dialog, FormField, Input } from '../../components/ui'
import { isApiError } from '../../services/api/client'
import { taskPriorities } from '../../services/api/work-management'
import type { Task, TaskCreateInput, TaskPriority, TaskUpdateInput } from '../../services/api/work-management'
import { taskPriorityLabels } from './task-labels'
import { TaskDeadlineInput } from './TaskDeadlineInput'
import { formatMinuteDeadline, parseMinuteDeadline } from './task-deadline'
import { formatEstimatedCompensation, parseEstimatedCompensation, parseTaskDocumentUrl, taskDocumentFields, TASK_DOCUMENT_URL_MAX_LENGTH } from './task-brief'
import type { TaskDocumentField } from './task-brief'

/** Browser-local input becomes an explicit UTC instant; empty means no deadline. */
export function parseLocalDeadline(value: string): string | null {
  if (!value) return null
  const parts = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2})(?:\.(\d{1,3}))?)?$/.exec(value)
  if (!parts) throw new TypeError('Invalid local deadline.')
  const [year, month, day, hour, minute, second, millisecond] = [
    Number(parts[1]), Number(parts[2]), Number(parts[3]), Number(parts[4]), Number(parts[5]), Number(parts[6] ?? 0), Number((parts[7] ?? '').padEnd(3, '0')),
  ]
  if (year === undefined || month === undefined || day === undefined || hour === undefined || minute === undefined || second === undefined || millisecond === undefined ||
    year < 1 || year > 9999 || month < 1 || month > 12 || day < 1 || day > 31 || hour > 23 || minute > 59 || second > 59) throw new TypeError('Invalid local deadline.')
  const instant = new Date(0)
  instant.setFullYear(year, month - 1, day)
  instant.setHours(hour, minute, second, millisecond)
  // Also reject nonexistent calendar dates and local times skipped by DST.
  if (instant.getFullYear() !== year || instant.getMonth() !== month - 1 || instant.getDate() !== day || instant.getHours() !== hour ||
    instant.getMinutes() !== minute || instant.getSeconds() !== second || instant.getUTCFullYear() < 1 || instant.getUTCFullYear() > 9999) throw new TypeError('Invalid local deadline.')
  return instant.toISOString()
}

export function formatLocalDeadline(value: string | null): string {
  if (value === null) return ''
  const instant = new Date(value)
  if (Number.isNaN(instant.getTime()) || instant.getFullYear() < 1 || instant.getFullYear() > 9999) return ''
  const pad = (number: number, length = 2) => String(number).padStart(length, '0')
  const base = `${pad(instant.getFullYear(), 4)}-${pad(instant.getMonth() + 1)}-${pad(instant.getDate())}T${pad(instant.getHours())}:${pad(instant.getMinutes())}`
  return instant.getSeconds() || instant.getMilliseconds()
    ? `${base}:${pad(instant.getSeconds())}${instant.getMilliseconds() ? `.${pad(instant.getMilliseconds(), 3)}` : ''}`
    : base
}

type SavedProps = { onSaved?: (task: Task) => void; onDenied?: () => void }
type ScopeProps = { profileId: string; workspaceId: string }
type TaskCreateProps = ScopeProps & SavedProps & {
  initialDescription?: string
  label?: string
  canCreate?: boolean
  onCreate: (input: TaskCreateInput, signal?: AbortSignal) => Promise<Task>
}
type TaskEditProps = ScopeProps & SavedProps & {
  task: Task
  canEdit?: boolean
  onUpdate: (input: TaskUpdateInput, signal?: AbortSignal) => Promise<Task>
}
type TaskStartProps = ScopeProps & SavedProps & {
  task: Pick<Task, 'id' | 'workspace_id' | 'can_start'>
  active?: boolean
  buttonClassName?: string
  onStart: (signal?: AbortSignal) => Promise<Task>
}
type FormProps = { onCancel: () => void; onPendingChange: (pending: boolean) => void } & SavedProps & (
  | { mode: 'create'; initialDescription?: string; onSubmit: TaskCreateProps['onCreate'] }
  | { mode: 'edit'; task: Task; onSubmit: TaskEditProps['onUpdate'] }
)
type Field = 'title' | 'description' | 'priority' | 'deadline' | 'target_profile_membership_id' | TaskDocumentField | 'estimated_compensation_vnd'
type Failure = { message: string; fields: Partial<Record<Field, string>> }

function FormFailure({ failure, ids, title = 'Chưa thể lưu công việc' }: { failure: Failure; ids: Partial<Record<Field, string>>; title?: string }) {
  const summary = useRef<HTMLDivElement>(null)
  useEffect(() => { if (failure) if (failure) summary.current?.focus() }, [failure])
  return <div ref={summary} className="form-summary" tabIndex={-1}>
    <Alert kind="error" title={title}>
      <p>{failure.message}</p>
      {Object.keys(failure.fields).length > 0 && <ul>{Object.entries(failure.fields).map(([field, message]) => {
        const target = ids[field as Field]
        return <li key={field}>{target ? <a href={`#${target}`} onClick={(event) => {
          event.preventDefault()
          document.getElementById(target)?.focus()
        }}>{message}</a> : message}</li>
      })}</ul>}
    </Alert>
  </div>
}

function formFailure(error: unknown, fields: readonly Field[], onDenied?: () => void): Failure {
  const apiError = isApiError(error) ? error : null
  const messages: Failure['fields'] = {}
  for (const field of fields) if (apiError?.fieldErrors[field]) messages[field] = apiError.fieldErrors[field]
  if (apiError?.kind === 'forbidden' || apiError?.status === 404) onDenied?.()
  return { message: apiError && apiError.status > 0 && apiError.status < 500 ? apiError.message : 'Chưa xác nhận được kết quả lưu. Hãy kiểm tra danh sách công việc trước khi gửi lại.', fields: messages }
}

function TaskForm(props: FormProps) {
  const [initial] = useState(props.mode === 'edit' ? props.task : null)
  const id = useId()
  const [title, setTitle] = useState(initial?.title ?? '')
  const [description, setDescription] = useState(props.mode === 'create' ? props.initialDescription ?? '' : initial?.description ?? '')
  const [priority, setPriority] = useState<TaskPriority>(initial?.priority ?? 'MEDIUM')
  const initialDeadline = formatMinuteDeadline(initial?.deadline ?? null)
  const [deadline, setDeadline] = useState(initialDeadline)
  const [documents, setDocuments] = useState<Record<TaskDocumentField, string>>({
    raw_video_url: initial?.raw_video_url ?? '', reference_video_url: initial?.reference_video_url ?? '',
    template_project_url: initial?.template_project_url ?? '', script_url: initial?.script_url ?? '',
  })
  const [compensation, setCompensation] = useState(formatEstimatedCompensation(initial?.estimated_compensation_vnd))
  const [pending, setPending] = useState(false)
  const [failure, setFailure] = useState<Failure | null>(null)
  const request = useRef<AbortController | null>(null)
  const ids = { title: `${id}-title`, description: `${id}-description`, priority: `${id}-priority`, deadline: `${id}-deadline`,
    raw_video_url: `${id}-raw`, reference_video_url: `${id}-reference`, template_project_url: `${id}-template`, script_url: `${id}-script`, estimated_compensation_vnd: `${id}-compensation` }
  let currentCompensation: string | null | undefined
  try { currentCompensation = parseEstimatedCompensation(compensation) } catch { currentCompensation = undefined }
  const changed = !initial || title.trim() !== initial.title || description !== (initial.description ?? '') || priority !== initial.priority || deadline !== initialDeadline ||
    taskDocumentFields.some(({ key }) => documents[key].trim() !== (initial[key] ?? '')) || currentCompensation !== (initial.estimated_compensation_vnd ?? null)
  useEffect(() => () => { request.current?.abort() }, [])

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (request.current || !changed) return
    const fields: Failure['fields'] = {}
    if (!title.trim() || title.trim().length > 255) fields.title = 'Nhập tên công việc từ 1 đến 255 ký tự.'
    if (!taskPriorities.some((value) => value === priority)) fields.priority = 'Chọn độ ưu tiên hợp lệ.'
    let parsedDeadline: string | null = null
    try { parsedDeadline = parseMinuteDeadline(deadline) } catch { fields.deadline = 'Nhập ngày dd/mm/yyyy hợp lệ, giờ 00–23 và phút 00–59.' }
    const parsedDocuments: Partial<Record<TaskDocumentField, string | null>> = {}
    for (const { key } of taskDocumentFields) {
      try { parsedDocuments[key] = parseTaskDocumentUrl(documents[key]) } catch { fields[key] = 'Nhập liên kết http:// hoặc https:// hợp lệ, tối đa 2.048 ký tự.' }
    }
    let parsedCompensation: string | null = null
    try { parsedCompensation = parseEstimatedCompensation(compensation) } catch { fields.estimated_compensation_vnd = 'Nhập số nguyên VNĐ không âm, tối đa 999.999.999.999.999.999; dấu chấm chỉ dùng để phân cách hàng nghìn.' }
    if (Object.keys(fields).length) { setFailure({ message: 'Vui lòng kiểm tra các thông tin bên dưới.', fields }); return }
    const controller = new AbortController()
    request.current = controller
    setPending(true)
    props.onPendingChange(true)
    setFailure(null)
    let saved: Task | undefined
    try {
      if (props.mode === 'create') {
        saved = await props.onSubmit({ title: title.trim(), description, priority, deadline: parsedDeadline,
          ...Object.fromEntries(Object.entries(parsedDocuments).filter(([, value]) => value !== null)),
          ...(parsedCompensation !== null ? { estimated_compensation_vnd: parsedCompensation } : {}),
        }, controller.signal)
      } else {
        const input: TaskUpdateInput = {
          ...(title.trim() !== initial?.title ? { title: title.trim() } : {}),
          ...(description !== (initial?.description ?? '') ? { description } : {}),
          ...(priority !== initial?.priority ? { priority } : {}),
          ...(deadline !== initialDeadline ? { deadline: parsedDeadline } : {}),
          ...Object.fromEntries(taskDocumentFields.filter(({ key }) => parsedDocuments[key] !== (initial?.[key] ?? null)).map(({ key }) => [key, parsedDocuments[key]])),
          ...(parsedCompensation !== (initial?.estimated_compensation_vnd ?? null) ? { estimated_compensation_vnd: parsedCompensation } : {}),
        }
        saved = await props.onSubmit(input, controller.signal)
      }
    } catch (error) {
      if (!controller.signal.aborted) setFailure(formFailure(error, ['title', 'description', 'priority', 'deadline', ...taskDocumentFields.map(({ key }) => key), 'estimated_compensation_vnd'], props.onDenied))
    } finally {
      if (!controller.signal.aborted) { request.current = null; setPending(false); props.onPendingChange(false) }
    }
    if (saved && !controller.signal.aborted) props.onSaved?.(saved)
  }

  return <form className="work-form" onSubmit={submit} noValidate aria-busy={pending || undefined}>
    {failure && <FormFailure failure={failure} ids={ids} />}
    <FormField id={ids.title} label="Tên công việc" hint="Bắt buộc. Tối đa 255 ký tự." error={failure?.fields.title}>
      <Input value={title} onChange={(event) => setTitle(event.target.value)} maxLength={255} required disabled={pending} autoComplete="off" />
    </FormField>
    <div className={`field${failure?.fields.description ? ' field--invalid' : ''}`}>
      <label className="field__label" htmlFor={ids.description}>Mô tả</label>
      <textarea className="input task-form-description" id={ids.description} rows={3} value={description} onChange={(event) => setDescription(event.target.value)} disabled={pending}
        aria-invalid={failure?.fields.description ? true : undefined} aria-describedby={failure?.fields.description ? `${ids.description}-error` : undefined} />
      {failure?.fields.description && <p className="field__error" id={`${ids.description}-error`}>{failure.fields.description}</p>}
    </div>
    <div className={`field${failure?.fields.priority ? ' field--invalid' : ''}`}>
      <label className="field__label" htmlFor={ids.priority}>Độ ưu tiên</label>
      <select className="input" id={ids.priority} value={priority} onChange={(event) => setPriority(event.target.value as TaskPriority)} disabled={pending}
        aria-invalid={failure?.fields.priority ? true : undefined} aria-describedby={failure?.fields.priority ? `${ids.priority}-error` : undefined}>
        {taskPriorities.map((value) => <option key={value} value={value}>{taskPriorityLabels[value]}</option>)}
      </select>
      {failure?.fields.priority && <p className="field__error" id={`${ids.priority}-error`}>{failure.fields.priority}</p>}
    </div>
    <TaskDeadlineInput id={ids.deadline} value={deadline} onChange={setDeadline} disabled={pending} error={failure?.fields.deadline} />
    <fieldset className="task-brief-fields" disabled={pending}>
      <legend>Tài liệu cho biên tập viên</legend>
      <p className="field__hint">Không bắt buộc. Liên kết có thể yêu cầu đăng nhập; hệ thống không tải nội dung hoặc tạo bản xem trước.</p>
      {taskDocumentFields.map(({ key, label }) => <FormField id={ids[key]} key={key} label={label} error={failure?.fields[key]}>
        <Input type="url" value={documents[key]} maxLength={TASK_DOCUMENT_URL_MAX_LENGTH} autoComplete="off" disabled={pending} onChange={(event) => setDocuments((current) => ({ ...current, [key]: event.target.value }))} />
      </FormField>)}
    </fieldset>
    <fieldset className="task-brief-fields" disabled={pending}>
      <legend>Thông tin công việc</legend>
      <FormField id={ids.estimated_compensation_vnd} label="Tiền công dự kiến (VNĐ)" error={failure?.fields.estimated_compensation_vnd} hint="Cho toàn bộ công việc, không nhân theo số người nhận; không phải xác nhận đã thanh toán.">
        <Input type="text" inputMode="numeric" value={compensation} maxLength={23} disabled={pending} autoComplete="off" onChange={(event) => setCompensation(event.target.value)} onBlur={() => {
          try { setCompensation(formatEstimatedCompensation(parseEstimatedCompensation(compensation))) } catch { /* Retain invalid draft for linked submit feedback. */ }
        }} />
      </FormField>
      <p className="field__hint">Chỉ quản lý có thẩm quyền và người đang được giao công việc hợp lệ được xem tiền công dự kiến.</p>
    </fieldset>
    <div className="work-actions task-form-actions">
      <Button type="submit" busy={pending} disabled={!changed}>{props.mode === 'edit' ? 'Lưu thay đổi' : 'Tạo công việc'}</Button>
      <Button variant="secondary" disabled={pending} onClick={props.onCancel}>Hủy</Button>
    </div>
  </form>
}

export function TaskCreate(props: TaskCreateProps) {
  return <ScopedTaskCreate key={`${props.profileId}:${props.workspaceId}`} {...props} />
}

function ScopedTaskCreate({ profileId, workspaceId, canCreate = false, initialDescription, label = 'Tạo công việc', onCreate, onSaved, onDenied }: TaskCreateProps) {
  const [open, setOpen] = useState(false)
  const [pending, setPending] = useState(false)
  const allowed = canCreate && Boolean(profileId) && Boolean(workspaceId)
  useEffect(() => { if (!allowed) { setOpen(false); setPending(false) } }, [allowed])
  if (!allowed) return null
  const close = () => { if (!pending) setOpen(false) }
  return <>
    <Button onClick={() => setOpen(true)}>{label}</Button>
    {open && <Dialog open busy={pending} title={label} className="task-form-dialog" onClose={close}>
      <TaskForm mode="create" initialDescription={initialDescription} onSubmit={onCreate} onPendingChange={setPending} onCancel={close} onDenied={onDenied}
        onSaved={(task) => { setOpen(false); onSaved?.(task) }} />
    </Dialog>}
  </>
}

export function TaskEdit(props: TaskEditProps) {
  return <ScopedTaskEdit key={`${props.profileId}:${props.workspaceId}:${props.task.id}`} {...props} />
}

function ScopedTaskEdit({ profileId, workspaceId, task, canEdit = false, onUpdate, onSaved, onDenied }: TaskEditProps) {
  const [open, setOpen] = useState(false)
  const [pending, setPending] = useState(false)
  const allowed = canEdit && Boolean(profileId) && task.workspace_id === workspaceId
  useEffect(() => { if (!allowed) { setOpen(false); setPending(false) } }, [allowed])
  if (!allowed) return null
  const close = () => { if (!pending) setOpen(false) }
  return <>
    <Button variant="secondary" onClick={() => setOpen(true)}>Chỉnh sửa công việc</Button>
    {open && <Dialog open busy={pending} title="Chỉnh sửa công việc" className="task-form-dialog" onClose={close}>
      <TaskForm mode="edit" task={task} onSubmit={onUpdate} onPendingChange={setPending} onCancel={close} onDenied={onDenied}
        onSaved={(saved) => { setOpen(false); onSaved?.(saved) }} />
    </Dialog>}
  </>
}

export function TaskStart(props: TaskStartProps) {
  return <ScopedTaskStart key={`${props.profileId}:${props.workspaceId}:${props.task.id}`} {...props} />
}

function ScopedTaskStart({ profileId, workspaceId, task, active = false, buttonClassName, onStart, onSaved, onDenied }: TaskStartProps) {
  const [pending, setPending] = useState(false)
  const [failure, setFailure] = useState<Failure | null>(null)
  const [needsRefresh, setNeedsRefresh] = useState(false)
  const request = useRef<AbortController | null>(null)
  const allowed = active && Boolean(profileId) && task.workspace_id === workspaceId && task.can_start === true
  useEffect(() => () => { request.current?.abort() }, [])
  useEffect(() => {
    if (!allowed) { request.current?.abort(); request.current = null; setPending(false) }
  }, [allowed])

  async function start() {
    if (request.current || !allowed || needsRefresh) return
    const controller = new AbortController()
    request.current = controller
    setPending(true)
    setFailure(null)
    let saved: Task | undefined
    try { saved = await onStart(controller.signal) } catch (error) {
      if (!controller.signal.aborted) {
        setFailure(formFailure(error, []))
        if (isApiError(error) && error.kind !== 'csrf' && [403, 404, 409].includes(error.status)) {
          setNeedsRefresh(true)
          onDenied?.()
        }
      }
    } finally {
      if (!controller.signal.aborted) { request.current = null; setPending(false) }
    }
    if (saved && !controller.signal.aborted) { setNeedsRefresh(true); onSaved?.(saved) }
  }

  if (!allowed && !failure) return null
  return <div>
    {failure && <FormFailure failure={failure} ids={{}} title="Chưa thể bắt đầu công việc" />}
    {allowed && !needsRefresh && <Button className={buttonClassName} busy={pending} onClick={() => { void start() }}>Bắt đầu công việc</Button>}
  </div>
}

export { TaskAssign } from './TaskAssignment'
