import { useRef, useState } from 'react'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { Link, useNavigate, useOutletContext, useParams, useSearchParams } from 'react-router'
import { ArrowRightIcon, CalendarDotsIcon, FileTextIcon, FolderOpenIcon, WalletIcon } from '@phosphor-icons/react'
import { Alert, Button, Card, EmptyState, ErrorState, PageSkeleton, Pagination } from '../components/ui'
import { PageHeader, dateLabel, periodLabel } from '../components/page'
import { TaskAssign, TaskCreate, TaskEdit, TaskStart } from '../features/tasks/TaskForms'
import { TaskDateInput } from '../features/tasks/TaskDeadlineInput'
import { formatVietnameseDeadline, isCanonicalTaskDate } from '../features/tasks/task-deadline'
import { formatEstimatedCompensation, taskDocumentFields, validTaskDocumentUrl } from '../features/tasks/task-brief'
import { taskPriorityLabels, taskStatusLabels } from '../features/tasks/task-labels'
import { formatEstimatedHours } from '../features/tasks/estimated-hours'
import { useWorkContext } from '../features/workspaces/useWorkContext'
import { TaskCollaboration } from '../features/collaboration/TaskCollaboration'
import type { CommentComposerHandle } from '../features/collaboration/TaskCollaboration'
import { TrashDeleteAction } from '../features/trash/TrashActions'
import { GeneratorEntry } from '../features/ai/GeneratorEntry'
import { FeedbackAnalyzer } from '../features/ai/FeedbackAnalyzer'
import { workApi, workKeys, taskStatuses, taskPriorities, taskOrderings } from '../services/api/work-management'
import { collaborationKeys } from '../services/api/collaboration'
import { isApiError } from '../services/api/client'
import type { Task, TaskFilters, TaskListItem, TaskPriority, TaskStatus, TaskOrdering } from '../services/api/work-management'

const orderingLabels: Record<TaskOrdering, string> = { created_at: 'Cũ nhất', '-created_at': 'Mới nhất', deadline: 'Thời hạn gần nhất', '-deadline': 'Thời hạn xa nhất', priority: 'Ưu tiên tăng dần', '-priority': 'Ưu tiên giảm dần' }
const pageValue = (raw: string | null) => raw && /^[1-9]\d*$/.test(raw) && Number.isSafeInteger(Number(raw)) ? Number(raw) : 1

export function filtersFromSearch(search: URLSearchParams): TaskFilters {
  const status = search.get('status'), priority = search.get('priority'), ordering = search.get('ordering')
  const filters: TaskFilters = {
    ...(taskStatuses.some((value) => value === status) ? { status: status as TaskStatus } : {}),
    ...(taskPriorities.some((value) => value === priority) ? { priority: priority as TaskPriority } : {}),
    ...(taskOrderings.some((value) => value === ordering) ? { ordering: ordering as TaskOrdering } : { ordering: '-created_at' }),
  }
  const after = search.get('deadline_after'), before = search.get('deadline_before')
  const validDate = (value: string | null): value is string => !!value && /^\d{4}-\d\d-\d\dT/.test(value) && Number.isFinite(Date.parse(value))
  return { ...filters, ...(validDate(after) ? { deadline_after: after } : {}), ...(validDate(before) ? { deadline_before: before } : {}) }
}

function TaskPills({ task }: { task: TaskListItem }) {
  return <div className="task-pills"><span className={`task-status task-status--${task.status.toLowerCase()}`}>{taskStatusLabels[task.status]}</span><span className={`task-priority task-priority--${task.priority.toLowerCase()}`}>{taskPriorityLabels[task.priority]}</span></div>
}
function Deadline({ task }: { task: TaskListItem }) {
  if (!task.deadline) return <span className="subtle-label">Chưa có thời hạn</span>
  const overdue = Date.parse(task.deadline) < Date.now() && !['COMPLETED', 'CANCELLED'].includes(task.status)
  return <span className={overdue ? 'task-overdue' : ''}><time dateTime={task.deadline}>{formatVietnameseDeadline(task.deadline)}</time>{overdue && <small>Quá hạn</small>}</span>
}
function assigneeLabel(task: TaskListItem): string {
  const assignment = task.active_assignment
  if (!assignment) return 'Chưa phân công'
  const name = assignment.display_name?.trim()
  // Old DTOs may lack the additive label. Never fall back to an identifier or
  // a roster lookup; only the current response may supply a person's name.
  if (name && !/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(name)) return name
  return assignment.display_name === null || ('profile_membership_id' in assignment && assignment.profile_membership_id === null)
    ? 'Thành viên không còn khả dụng' : 'Thành viên được phân công'
}
function TaskRows({ tasks, profileId, workspaceId, base, active, revision, onStarted, onDenied }: {
  tasks: TaskListItem[]; profileId: string; workspaceId: string; base: string; active: boolean; revision: number
  onStarted: (task: Task) => void; onDenied: () => void
}) {
  return <ul className="task-list" aria-label="Danh sách công việc">{tasks.map((task) => {
    const detailUrl = `${base}/${task.id}`
    const preview = task.can_view_details === false
    return <li key={task.id} className={preview ? 'task-row task-row--preview' : 'task-row'}>
      <div className="task-row__main">
        {task.can_view_details === false ? <span className="task-title">{task.title}</span> : <>
          <Link to={detailUrl} className="task-title">{task.title}</Link>
          {task.description && <p className="task-preview">{task.description}</p>}
        </>}
        <div className="task-row__metadata">
          {task.can_view_details !== false && <span className="task-updated">Cập nhật {dateLabel(task.updated_at)}</span>}
          <span className="task-assignee">{assigneeLabel(task)}</span>
        </div>
      </div>
      <TaskPills task={task} /><div className="task-row__deadline"><Deadline task={task} /></div>
      {preview ? <div className="task-row__start"><TaskStart key={revision} profileId={profileId} workspaceId={workspaceId}
        task={task} active={active} buttonClassName="task-start-button" onStart={(signal) => workApi.startTask(profileId, workspaceId, task.id, signal)}
        onSaved={onStarted} onDenied={onDenied} /></div>
        : <Link to={detailUrl} className="task-open" aria-label={`Xem ${task.title}`}><ArrowRightIcon aria-hidden="true" /></Link>}
    </li>
  })}</ul>
}
function TaskFiltersForm({ initial, onApply }: { initial: TaskFilters; onApply: (search: URLSearchParams) => void }) {
  const [status, setStatus] = useState(initial.status || '')
  const [priority, setPriority] = useState(initial.priority || '')
  const [ordering, setOrdering] = useState<string>(initial.ordering || '-created_at')
  const [after, setAfter] = useState(initial.deadline_after?.slice(0, 10) || '')
  const [before, setBefore] = useState(initial.deadline_before?.slice(0, 10) || '')
  const [error, setError] = useState('')
  return <form className="task-filters" onSubmit={(event) => {
    event.preventDefault()
    if ((after && !isCanonicalTaskDate(after)) || (before && !isCanonicalTaskDate(before)) || (after && before && after > before)) { setError('Khoảng thời hạn chưa hợp lệ. Nhập ngày dd/mm/yyyy; ngày bắt đầu phải trước hoặc bằng ngày kết thúc.'); return }
    const query = new URLSearchParams()
    if (status) query.set('status', status)
    if (priority) query.set('priority', priority)
    query.set('ordering', ordering)
    if (after) query.set('deadline_after', `${after}T00:00:00Z`)
    if (before) query.set('deadline_before', `${before}T23:59:59.999999Z`)
    setError(''); onApply(query)
  }}>
    <label>Trạng thái<select aria-label="Trạng thái" className="input" value={status} onChange={(e) => setStatus(e.target.value)}><option value="">Tất cả trạng thái</option>{taskStatuses.map((value) => <option key={value} value={value}>{taskStatusLabels[value]}</option>)}</select></label>
    <label>Độ ưu tiên<select aria-label="Độ ưu tiên" className="input" value={priority} onChange={(e) => setPriority(e.target.value)}><option value="">Tất cả độ ưu tiên</option>{taskPriorities.map((value) => <option key={value} value={value}>{taskPriorityLabels[value]}</option>)}</select></label>
    <label>Sắp xếp<select aria-label="Sắp xếp" className="input" value={ordering} onChange={(e) => setOrdering(e.target.value)}>{taskOrderings.map((value) => <option key={value} value={value}>{orderingLabels[value]}</option>)}</select></label>
    <fieldset className="task-filter-dates" aria-label="Khoảng thời hạn (UTC)">
      <TaskDateInput id="task-filter-after" label="Thời hạn từ ngày (UTC)" value={after} onChange={setAfter} />
      <TaskDateInput id="task-filter-before" label="Thời hạn đến ngày (UTC)" value={before} onChange={setBefore} />
    </fieldset>
    <div className="work-actions"><Button type="submit" variant="secondary">Áp dụng bộ lọc</Button><Button variant="ghost" onClick={() => onApply(new URLSearchParams())}>Xóa bộ lọc</Button></div>
    {error && <Alert kind="error">{error}</Alert>}
  </form>
}

export function TasksPage() {
  const { profileId = '', workspaceId = '' } = useParams()
  return <ScopedTasksPage key={`${profileId}:${workspaceId}`} profileId={profileId} workspaceId={workspaceId} />
}
function ScopedTasksPage({ profileId, workspaceId }: { profileId: string; workspaceId: string }) {
  const context = useWorkContext(profileId, workspaceId)
  const navigate = useNavigate()
  const [search, setSearch] = useSearchParams()
  const [pageSearch, setPageSearch] = useState('')
  const [notice, setNotice] = useState('')
  const filters = filtersFromSearch(search), page = pageValue(search.get('page'))
  const invalidRange = !!(filters.deadline_after && filters.deadline_before && Date.parse(filters.deadline_after) > Date.parse(filters.deadline_before))
  const tasks = useQuery({ queryKey: workKeys.tasks(profileId, workspaceId, filters, page), queryFn: ({ signal }) => workApi.tasks(profileId, workspaceId, filters, page, signal), enabled: context.workspace.isSuccess && !invalidRange, refetchOnMount: 'always' })
  const base = `/profiles/${profileId}/workspaces/${workspaceId}`
  if (context.profile.isError || context.workspace.isError) return <><PageHeader compact title="Nội dung không khả dụng" back={{ to: `/profiles/${profileId}/workspaces`, label: 'Không gian làm việc' }} /><ErrorState error={context.profile.error || context.workspace.error} /></>
  if (!context.workspace.data) return <PageSkeleton />
  const visible = tasks.data?.results.filter((task) => task.title.toLocaleLowerCase('vi-VN').includes(pageSearch.trim().toLocaleLowerCase('vi-VN'))) || []
  return <><PageHeader compact eyebrow={context.workspace.data.name} title="Công việc" back={{ to: base, label: 'Thông tin không gian' }} action={<div className="ai-entry-actions"><TaskCreate profileId={profileId} workspaceId={workspaceId} canCreate={context.active && context.capabilities.data?.manageTasks} onCreate={(input, signal) => workApi.createTask(profileId, workspaceId, input, signal)} onSaved={() => { context.invalidate(); setNotice('Đã tạo công việc. Bạn có thể mở chi tiết để phân công.'); }} onDenied={context.denied} /><GeneratorEntry profileId={profileId} workspaceId={workspaceId} allowed={context.active && context.capabilities.data?.manageTasks === true} /></div>} />
    {!context.active && <Alert>Không gian hoặc tổ chức đã lưu trữ. Công việc được giữ ở chế độ chỉ đọc.</Alert>}
    {notice && <Alert kind="success">{notice}</Alert>}
    <Card className="task-filter-card"><TaskFiltersForm key={search.toString()} initial={filters} onApply={(next) => { setPageSearch(''); setSearch(next) }} /></Card>
    <section className="task-results work-panel" aria-label="Danh sách công việc"><div className="list-toolbar"><p>{tasks.data ? <><strong>{tasks.data.count.toLocaleString('vi-VN')}</strong> công việc theo bộ lọc trên máy chủ</> : 'Danh sách công việc'}</p><label className="page-search">Tìm trong trang<input className="input" type="search" value={pageSearch} onChange={(e) => setPageSearch(e.target.value)} placeholder="Tên công việc trên trang này" /></label></div>
    {invalidRange ? <Alert kind="error">Khoảng thời hạn trong đường dẫn chưa hợp lệ. Hãy sửa hoặc xóa bộ lọc.</Alert> : tasks.isError ? <ErrorState error={tasks.error} onRetry={() => void tasks.refetch()} /> : tasks.isPending || !tasks.isFetchedAfterMount ? <PageSkeleton /> : <>{visible.length ? <TaskRows tasks={visible} base={`${base}/tasks`} profileId={profileId} workspaceId={workspaceId} active={context.active} revision={tasks.dataUpdatedAt}
      onStarted={(started) => { context.invalidate(); navigate(`${base}/tasks/${started.id}`) }} onDenied={context.denied}
    /> : <EmptyState title="Chưa tìm thấy công việc" description={pageSearch ? 'Không có tên phù hợp trong trang hiện tại. Thử xóa từ khóa hoặc chuyển trang.' : 'Chưa có công việc phù hợp trong không gian và bộ lọc này.'} />}<Pagination page={page} count={tasks.data.count} onPageChange={(next) => { const query = new URLSearchParams(search); query.set('page', String(next)); setSearch(query) }} /></>}
    </section>
    {context.capabilities.isError && <p className="read-note">Chưa xác minh được quyền thao tác. Các nút chỉnh sửa tạm thời được ẩn.</p>}
  </>
}

export function TaskDetailPage() {
  const { profileId = '', workspaceId = '', taskId = '' } = useParams()
  const session = useOutletContext<{ currentUserId: string } | null>()
  return <ScopedTaskDetail key={`${profileId}:${workspaceId}:${taskId}`} profileId={profileId} workspaceId={workspaceId} taskId={taskId} currentUserId={session?.currentUserId || ''} />
}
function ScopedTaskDetail({ profileId, workspaceId, taskId, currentUserId }: { profileId: string; workspaceId: string; taskId: string; currentUserId: string }) {
  const client = useQueryClient()
  const context = useWorkContext(profileId, workspaceId)
  const commentComposer = useRef<CommentComposerHandle>(null)
  const [memberPage, setMemberPage] = useState(1), [notice, setNotice] = useState(''), [membersOpened, setMembersOpened] = useState(false)
  const taskKey = workKeys.task(profileId, workspaceId, taskId)
  const task = useQuery<Task | null>({ queryKey: taskKey, enabled: context.workspace.isSuccess, refetchOnMount: 'always',
    queryFn: async ({ signal }) => {
      try {
        return await workApi.task(profileId, workspaceId, taskId, signal)
      } catch (error) {
        if (!signal.aborted && isApiError(error) && [403, 404].includes(error.status)) {
          client.setQueryData(taskKey, null)
          client.removeQueries({ queryKey: collaborationKeys.scope(currentUserId, profileId, workspaceId, taskId) })
        }
        throw error
      }
    },
  })
  const canManage = context.active && context.capabilities.data?.manageTasks === true
  const members = useQuery({ queryKey: workKeys.members(profileId, workspaceId, memberPage), queryFn: ({ signal }) => workApi.members(profileId, workspaceId, memberPage, signal), enabled: task.isSuccess && canManage && membersOpened })
  const base = `/profiles/${profileId}/workspaces/${workspaceId}/tasks`
  function saved(savedTask?: Task) {
    if (savedTask && savedTask.id === taskId && savedTask.workspace_id === workspaceId) {
      // This is the server-confirmed response, never an optimistic assignment.
      // Cancel older reads so they cannot restore a previous assignee/name/pay.
      void client.cancelQueries({ queryKey: workKeys.task(profileId, workspaceId, taskId), exact: true })
      client.setQueryData(workKeys.task(profileId, workspaceId, taskId), savedTask)
    }
    context.invalidate(); setNotice('Đã lưu thay đổi công việc.')
  }
  if (context.profile.isError || context.workspace.isError || task.isError) return <><PageHeader compact title="Nội dung không khả dụng" back={{ to: base, label: 'Công việc' }} /><ErrorState error={context.profile.error || context.workspace.error || task.error} /></>
  if (!task.isFetchedAfterMount || !task.data || !context.workspace.data) return <PageSkeleton />
  const value = task.data
  return <><PageHeader compact eyebrow={context.workspace.data.name} title={value.title} back={{ to: base, label: 'Công việc' }} action={<div className="work-page-actions"><TaskPills task={value} /><TaskEdit profileId={profileId} workspaceId={workspaceId} task={value} canEdit={canManage} onUpdate={(input, signal) => workApi.updateTask(profileId, workspaceId, taskId, input, signal)} onSaved={saved} onDenied={context.denied} />
      {value.can_delete === true && <TrashDeleteAction objectType="TASK" objectId={value.id} title={value.title} canDelete onDenied={context.denied} />}</div>} />
    {notice && <Alert kind="success">{notice}</Alert>}
    {!context.active && <Alert>Không gian hoặc tổ chức đã lưu trữ. Chỉ có thể xem công việc.</Alert>}
    <div className="task-detail-grid">
      <Card className="workspace-about task-description-card">
        <h2 className="work-panel-title"><FileTextIcon aria-hidden="true" />Thông tin công việc</h2>
        {/* biome-ignore lint/a11y/noNoninteractiveTabindex: This bounded scroll region needs keyboard focus for reading long descriptions. */}
        <section className="task-description-scroll" aria-label="Mô tả công việc" tabIndex={0}>
          <p className="preserve-text task-description-text">{value.description || 'Công việc chưa có mô tả.'}</p>
        </section>
      </Card>
      <Card className="workspace-facts work-facts"><h2 className="work-panel-title"><CalendarDotsIcon aria-hidden="true" />Thời hạn và phân công</h2><dl><div><dt>Thời hạn · {Intl.DateTimeFormat().resolvedOptions().timeZone}</dt><dd><Deadline task={value} /></dd></div>{value.estimated_hours != null && <div><dt>Số giờ ước tính</dt><dd>{formatEstimatedHours(value.estimated_hours)}</dd></div>}<div><dt>Phân công</dt><dd className="break-code">{assigneeLabel(value)}</dd></div><div><dt>Ngày tạo</dt><dd>{dateLabel(value.created_at)}</dd></div><div><dt>Cập nhật gần nhất</dt><dd>{dateLabel(value.updated_at)}</dd></div><div><dt>Kỳ làm việc</dt><dd>{periodLabel(context.workspace.data.period)}</dd></div></dl><div className="work-actions"><TaskAssign profileId={profileId} workspaceId={workspaceId} task={value} canAssign={canManage && ['PENDING', 'ASSIGNED', 'WORKING'].includes(value.status)} onOpen={() => setMembersOpened(true)} members={members.data} membersPage={memberPage} membersLoading={members.isPending} membersError={members.error} onMembersPageChange={setMemberPage} onRetryMembers={() => void members.refetch()} onAssign={(input, signal) => workApi.assignTask(profileId, workspaceId, taskId, input, signal)} onUnassign={(input, signal) => workApi.unassignTask(profileId, workspaceId, taskId, input, signal)} onSaved={saved} onDenied={context.denied} /></div></Card>
    {taskDocumentFields.some(({ key }) => validTaskDocumentUrl(value[key])) && <Card className="task-brief-documents"><h2 className="work-panel-title"><FolderOpenIcon aria-hidden="true" />Tài liệu và nguyên liệu</h2><ul>{taskDocumentFields.map(({ key, label, action }) => {
      const url = value[key]
      return validTaskDocumentUrl(url) ? <li className="task-document-row" key={key}><span>{label}</span><a href={url} target="_blank" rel="noopener noreferrer" className="text-link">{action}<ArrowRightIcon aria-hidden="true" /></a></li> : null
    })}</ul></Card>}
    {value.estimated_compensation_vnd !== null && value.estimated_compensation_vnd !== undefined && <Card className="task-brief-compensation"><h2 className="work-panel-title"><WalletIcon aria-hidden="true" />Tiền công dự kiến</h2><p className="task-brief-amount">{formatEstimatedCompensation(value.estimated_compensation_vnd)} VNĐ</p><p className="read-note">Cho toàn bộ công việc. Không nhân theo số người nhận. Chưa xác nhận thanh toán.</p></Card>}
    </div>
    {currentUserId && <TaskCollaboration profileId={profileId} workspaceId={workspaceId} task={value} currentUserId={currentUserId} active={context.active && task.isSuccess} canManage={canManage} composerRef={commentComposer} onChanged={() => context.invalidate()} onDenied={context.denied} />}
    {currentUserId && <FeedbackAnalyzer profileId={profileId} workspaceId={workspaceId} taskId={taskId} allowed={canManage} onDenied={context.denied} onDraftComment={(text) => commentComposer.current?.appendDraft(text) ?? 'unavailable'} />}
  </>
}
