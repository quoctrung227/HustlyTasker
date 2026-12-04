import { FileVideoIcon, UploadSimpleIcon } from '@phosphor-icons/react'
import { useEffect, useId, useRef, useState } from 'react'
import type { DragEvent, FormEvent, ReactNode } from 'react'
import { dateTimeLabel } from '../../components/page'
import { Alert, Button, Card, FormField, Input, PageSkeleton } from '../../components/ui'
import type { AiProposal } from '../../services/api/ai'
import { isApiError } from '../../services/api/client'
import { isObservedVideoFinding, validVideoText, videoApi, videoCategories, videoCertainties, videoRequirementsMaxLength } from '../../services/api/video-analysis'
import type { VideoAnalysis, VideoAvailability, VideoObservation, VideoProposalInput } from '../../services/api/video-analysis'
import { TaskDeadlineInput } from '../tasks/TaskDeadlineInput'
import { parseLocalDeadline } from '../tasks/TaskForms'
import './VideoGenerator.css'

const steps = ['Tải video mẫu', 'Rà soát phân tích', 'Xem lại bản nháp'] as const
const number = new Intl.NumberFormat('vi-VN', { maximumFractionDigits: 1 })
const fileAccept = '.mp4,.mov,.webm,video/mp4,video/quicktime,video/webm'
const reviewGroups = {
  observed: { label: 'Quan sát từ video mẫu', empty: 'Chưa có quan sát trực tiếp.' },
  suggested: { label: 'Gợi ý kỹ thuật dựng', empty: 'Chưa có gợi ý kỹ thuật dựng.' },
  verify: { label: 'Nội dung cần xác minh', empty: 'Chưa có nhận xét cần xác minh.' },
} as const
type ReviewGroup = keyof typeof reviewGroups
type ReviewFinding = { item: VideoObservation; index: number }

function reviewGroup(item: VideoObservation): ReviewGroup {
  if (item.category === 'PRODUCTION' && item.certainty !== 'UNKNOWN') return 'suggested'
  if (isObservedVideoFinding(item)) return 'observed'
  return 'verify'
}

export function VideoGeneratorSteps({ step }: { step: 1 | 2 | 3 }) {
  return <ol className="ai-video-steps" aria-label="Các bước tạo công việc từ video">
    {steps.map((label, index) => <li key={label} aria-current={step === index + 1 ? 'step' : undefined}>
      <span>{index + 1}</span>{label}
    </li>)}
  </ol>
}

function frameTime(ms: number) {
  return `${String(Math.floor(ms / 60000)).padStart(2, '0')}:${String(Math.floor(ms / 1000) % 60).padStart(2, '0')},${String(ms % 1000).padStart(3, '0')}`
}

function frameFailureReason(code: string) {
  switch (code) {
    case 'INVALID_PROVIDER_RESPONSE': return 'Dịch vụ AI trả dữ liệu không hợp lệ.'
    case 'PROVIDER_TIMEOUT': return 'Dịch vụ AI hết thời gian phản hồi.'
    case 'RATE_LIMITED':
    case 'BUDGET_EXCEEDED': return 'Lượt phân tích đã chạm hạn mức AI.'
    case 'PROVIDER_UNAVAILABLE': return 'Dịch vụ AI tạm thời không khả dụng.'
    case 'AI_REFUSED': return 'Dịch vụ AI không trả được kết quả có thể sử dụng.'
    default: return 'Máy chủ chưa nhận được kết quả hợp lệ cho khung hình này.'
  }
}

export function videoMessage(code: string | null | undefined): string {
  switch (code) {
    case 'AI_MIGRATION_REQUIRED': return 'Phân tích video đang chờ cập nhật cơ sở dữ liệu.'
    case 'AI_DISABLED':
    case 'AI_NOT_CONFIGURED':
    case 'VIDEO_DECODER_UNAVAILABLE': return 'Phân tích video chưa được cấu hình trên máy chủ.'
    case 'VIDEO_TOO_LARGE': return 'Video vượt giới hạn dung lượng. Hãy chọn tệp nhỏ hơn.'
    case 'VIDEO_TOO_LONG': return 'Video vượt giới hạn thời lượng. Hãy chọn đoạn ngắn hơn.'
    case 'VIDEO_INVALID': return 'Không đọc được video. Hãy kiểm tra định dạng, chất lượng tệp và codec.'
    case 'INPUT_TOO_LARGE': return 'Nội dung vượt giới hạn đầu vào của mô hình. Hãy rút ngắn chỉnh sửa hoặc yêu cầu bổ sung.'
    case 'VIDEO_PROCESSING_TIMEOUT':
    case 'PROVIDER_TIMEOUT': return 'Đã hết thời gian xử lý. Hãy kiểm tra lại trạng thái trước khi gửi yêu cầu mới.'
    case 'RATE_LIMITED':
    case 'BUDGET_EXCEEDED': return 'Đã đạt hạn mức AI. Hãy chờ trước khi kiểm tra hoặc gửi yêu cầu mới.'
    case 'EXPIRED': return 'Kết quả phân tích đã hết hạn.'
    case 'INVALID_PROVIDER_RESPONSE':
    case 'AI_REFUSED':
    case 'VIDEO_ANALYSIS_FAILED': return 'Không có kết quả phân tích hoàn chỉnh từ video này.'
    default: return 'Chưa thể xử lý phân tích video. Hãy kiểm tra lại trạng thái hoặc dùng mô tả văn bản.'
  }
}

function errorText(error: unknown) {
  if (!isApiError(error)) return videoMessage(null)
  if (error.code === 'RATE_LIMITED' && error.retryAfterSeconds) {
    return `Đã đạt hạn mức AI. Hãy chờ ít nhất ${number.format(error.retryAfterSeconds)} giây.`
  }
  if (error.status === 413) return videoMessage('VIDEO_TOO_LARGE')
  return error.code ? videoMessage(error.code) : error.message
}

function ambiguous(error: unknown) {
  return !isApiError(error) || error.kind === 'network' || error.kind === 'invalid-response' ||
    error.status === 409 || error.status >= 500
}

type Operation = 'upload' | 'lookup' | 'propose'
type ProposalAttempt = { input: VideoProposalInput; key: string }
type Props = {
  manualForm: (description: string) => ReactNode
  profileId: string; workspaceId: string; analysisId: string; availability?: VideoAvailability
  onAnalysis: (id: string) => void; onProposal: (proposal: AiProposal, analysisId: string) => void
  onExistingProposal: (proposalId: string, analysisId: string) => void
  onBusyChange: (busy: boolean) => void; onTouched: (touched: boolean) => void; onDenied: () => void; onUseText: () => void
}

export function VideoGenerator({ profileId, workspaceId, analysisId, availability, onAnalysis, onProposal, onExistingProposal, onBusyChange, onTouched, onDenied, onUseText, manualForm }: Props) {
  const id = useId()
  const [file, setFile] = useState<File | null>(null)
  const [preview, setPreview] = useState('')
  const [duration, setDuration] = useState<number | null>(null)
  const [share, setShare] = useState(false)
  const [analysis, setAnalysis] = useState<VideoAnalysis | null>(null)
  const [included, setIncluded] = useState<boolean[]>([])
  const [acceptedPartial, setAcceptedPartial] = useState(false)
  const [requirements, setRequirements] = useState('')
  const [taskCount, setTaskCount] = useState('')
  const [deadline, setDeadline] = useState('')
  const [pending, setPending] = useState<Operation | null>(null)
  const [failure, setFailure] = useState<string | null>(null)
  const request = useRef<AbortController | null>(null)
  const summary = useRef<HTMLDivElement>(null)
  const heading = useRef<HTMLHeadingElement>(null)
  const fileInput = useRef<HTMLInputElement>(null)
  const chooseFile = useRef<HTMLButtonElement>(null)
  const uploadAttempt = useRef<{ file: File; key: string } | null>(null)
  const proposalAttempt = useRef<ProposalAttempt | null>(null)
  const appliedAnalysis = useRef<string | null>(null)
  const previousAnalysisId = useRef(analysisId)
  const analysisStatus = analysis?.status
  const noEvidence = analysisStatus === 'NO_EVIDENCE'
  const partial = analysis?.partial
  const failedFrames = partial?.failed_frames ?? (partial?.failed_frame ? [partial.failed_frame] : [])
  const emptyFrames = analysis?.no_evidence_frames ?? []
  const remainingFrames = partial ? partial.expected_frames - (analysis?.frames.length ?? 0) - failedFrames.length - emptyFrames.length : 0
  const reviewable = analysisStatus === 'SUCCEEDED' || analysisStatus === 'PARTIAL'
  const hasResult = reviewable || noEvidence
  const grouped: Record<ReviewGroup, ReviewFinding[]> = { observed: [], suggested: [], verify: [] }
  analysis?.observations.forEach((item, index) => { grouped[reviewGroup(item)].push({ item, index }) })
  const observations = grouped.observed.filter(({ index }) => included[index]).map(({ item }) => item)
  const approvedSuggestions = grouped.suggested.filter(({ index }) => included[index]).map(({ index }) => index)
  const hasProposalInput = observations.length > 0
  const canPropose = hasProposalInput && (!partial || acceptedPartial)

  useEffect(() => {
    if (!file || typeof URL.createObjectURL !== 'function') return
    const url = URL.createObjectURL(file)
    setPreview(url)
    return () => URL.revokeObjectURL(url)
  }, [file])
  useEffect(() => () => { request.current?.abort(); request.current = null; onBusyChange(false) }, [onBusyChange])
  useEffect(() => { if (failure) summary.current?.focus() }, [failure])
  useEffect(() => { if (hasResult) heading.current?.focus() }, [hasResult])

  async function run(operation: Operation, work: (signal: AbortSignal) => Promise<void>, failed: (error: unknown) => void) {
    if (request.current) return
    const controller = new AbortController()
    request.current = controller
    setPending(operation)
    onBusyChange(true)
    setFailure(null)
    try {
      await work(controller.signal)
    } catch (error) {
      if (request.current === controller) {
        if (isApiError(error) && error.status === 403 && error.kind !== 'csrf') onDenied()
        failed(error)
      }
    } finally {
      if (request.current === controller) {
        request.current = null
        setPending(null)
        onBusyChange(false)
      }
    }
  }

  function receive(value: VideoAnalysis) {
    const fresh = appliedAnalysis.current !== value.id
    appliedAnalysis.current = value.id
    setAnalysis(value)
    if (fresh || included.length === 0) {
      setIncluded(value.observations.map((item) => reviewGroup(item) === 'observed'))
      setAcceptedPartial(false)
    }
    if (value.synthesis_error_code || value.proposal_id || (value.status !== 'SUCCEEDED' && value.status !== 'PARTIAL')) proposalAttempt.current = null
    if (value.status !== 'PROCESSING') uploadAttempt.current = null
  }

  function lookup() {
    if (!analysisId) return
    void run('lookup', async (signal) => {
      const value = await videoApi.analysis(profileId, workspaceId, analysisId, signal)
      if (!signal.aborted) receive(value)
    }, (error) => setFailure(errorText(error)))
  }

  const lookupRef = useRef(lookup)
  lookupRef.current = lookup
  useEffect(() => {
    const restore = !!analysisId && appliedAnalysis.current !== analysisId
    if (previousAnalysisId.current !== analysisId && (!analysisId || restore)) {
      request.current?.abort()
      request.current = null
      proposalAttempt.current = null
      setAnalysis(null); setIncluded([]); setAcceptedPartial(false); setRequirements(''); setTaskCount(''); setDeadline(''); setPending(null)
      onBusyChange(false)
    }
    previousAnalysisId.current = analysisId
    if (restore) lookupRef.current()
  }, [analysisId, onBusyChange])

  function selectFile(next: File | undefined) {
    if (!next || !availability?.enabled || request.current) return
    if (!/\.(?:mp4|mov|webm)$/i.test(next.name) || next.size === 0) { clearUpload(); setFailure(videoMessage('VIDEO_INVALID')); return }
    if (next.size > availability.max_size_bytes) { clearUpload(); setFailure(videoMessage('VIDEO_TOO_LARGE')); return }
    uploadAttempt.current = null
    setFile(next); setPreview(''); setDuration(null); setShare(false); setFailure(null)
    onTouched(true)
  }

  function drop(event: DragEvent<HTMLDivElement>) {
    event.preventDefault()
    if (uploadAttempt.current || request.current) return
    if (event.dataTransfer.files.length > 1) { setFailure('Hãy chọn một video cho mỗi lần phân tích.'); return }
    selectFile(event.dataTransfer.files[0])
  }

  function clearUpload() {
    setFile(null); setPreview(''); setDuration(null); setShare(false); setFailure(null)
    uploadAttempt.current = null
    if (fileInput.current) fileInput.current.value = ''
    onTouched(false)
    chooseFile.current?.focus()
  }

  function restart() {
    appliedAnalysis.current = null
    proposalAttempt.current = null
    setAnalysis(null); setIncluded([]); setAcceptedPartial(false); setRequirements(''); setTaskCount(''); setDeadline('')
    clearUpload()
    onAnalysis('')
  }

  function submitUpload(event: FormEvent) {
    event.preventDefault()
    if (request.current || !file || !share || !availability?.enabled || (duration !== null && duration > availability.max_duration_seconds)) return
    const attempt = uploadAttempt.current ?? { file, key: crypto.randomUUID() }
    uploadAttempt.current = attempt
    void run('upload', async (signal) => {
      const value = await videoApi.analyze(profileId, workspaceId, attempt.file, attempt.key, signal)
      if (signal.aborted) return
      receive(value)
      uploadAttempt.current = null
      onTouched(false)
      onAnalysis(value.id)
    }, (error) => {
      if (!ambiguous(error)) uploadAttempt.current = null
      setFailure(ambiguous(error)
        ? `${errorText(error)} Bạn có thể khôi phục bằng đúng yêu cầu tải lên ban đầu.`
        : errorText(error))
    })
  }

  function propose(event: FormEvent) {
    event.preventDefault()
    if (!availability?.enabled || !analysis || !reviewable || !canPropose || analysis.synthesis_error_code ||
        analysis.proposal_id || Date.parse(analysis.expires_at) <= Date.now() || request.current) return
    let attempt = proposalAttempt.current
    if (!attempt) {
      if (!validVideoText(requirements, videoRequirementsMaxLength)) {
        setFailure('Kiểm tra yêu cầu bổ sung của quản lý. Nội dung được tối đa 1.200 ký tự.')
        return
      }
      const count = taskCount === '' ? undefined : Number(taskCount)
      if (count !== undefined && (!Number.isInteger(count) || count < 1 || count > 20)) {
        setFailure('Số công việc cần là số nguyên từ 1 đến 20.')
        return
      }
      let targetDeadline: string | null
      try { targetDeadline = parseLocalDeadline(deadline) } catch {
        setFailure('Nhập thời hạn hợp lệ theo múi giờ thiết bị.')
        return
      }
      attempt = { key: crypto.randomUUID(), input: {
        observations,
        ...(partial ? { accept_partial: true } : {}),
        ...(approvedSuggestions.length ? { approved_suggestions: approvedSuggestions } : {}),
        ...(requirements.trim() ? { requirements } : {}),
        ...(count === undefined ? {} : { task_count: count }),
        ...(targetDeadline ? { target_deadline: targetDeadline } : {}),
      } }
      proposalAttempt.current = attempt
    }
    const { input, key } = attempt
    void run('propose', async (signal) => {
      const value = await videoApi.propose(profileId, workspaceId, analysis.id, input, key, signal)
      if (!signal.aborted) onProposal(value, analysis.id)
    }, (error) => {
      if (!ambiguous(error)) proposalAttempt.current = null
      if (isApiError(error) && error.code === 'INPUT_TOO_LARGE') {
        setFailure('Nội dung tạo bản nháp vượt giới hạn. Hãy bỏ chọn bớt quan sát hoặc gợi ý, hoặc rút ngắn yêu cầu bổ sung. Kết quả phân tích và lựa chọn hiện tại vẫn được giữ.')
        return
      }
      setFailure(ambiguous(error) ? `${errorText(error)} Hãy kiểm tra bản nháp trên máy chủ trước khi gửi lại yêu cầu cũ.` : errorText(error))
    })
  }

  const expired = analysis?.status === 'EXPIRED' || !!analysis && Date.parse(analysis.expires_at) <= Date.now()
  const showResult = hasResult && !expired
  const ResultLayout = noEvidence ? 'section' : 'form'
  const FindingsLayout = noEvidence ? 'div' : 'fieldset'
  const waiting = pending === 'lookup' && !analysis
  const uploadLocked = !!pending || !!uploadAttempt.current
  const proposalLocked = !!pending || !!proposalAttempt.current
  const fileTooLong = duration !== null && availability !== undefined && duration > availability.max_duration_seconds
  const actionStatus = pending === 'upload' ? 'Đang tải video và phân tích các khung hình…'
    : pending === 'propose' ? 'Đang tổng hợp bản nháp công việc…'
      : pending === 'lookup' ? 'Đang kiểm tra kết quả trên máy chủ…' : null

  if (waiting) return <PageSkeleton label="Đang khôi phục phân tích video…" />

  return <Card className="ai-brief-card ai-video-card">
    <VideoGeneratorSteps step={showResult ? 2 : 1} />
    {failure && <div className="form-summary" tabIndex={-1} ref={summary}><Alert title="Cần kiểm tra lại" kind="error">{failure}</Alert></div>}
    {actionStatus && <p role="status" className="field__hint">{actionStatus}</p>}
    {analysis?.proposal_id && <Button disabled={!!pending} onClick={() => {
      const proposalId = analysis.proposal_id
      if (proposalId) onExistingProposal(proposalId, analysis.id)
    }}>Mở bản nháp công việc</Button>}
    {expired ? <div className="work-form"><Alert title="Phân tích đã hết hạn">Bạn có thể chọn video khác để bắt đầu một lượt phân tích mới.</Alert>
      <Button variant="secondary" onClick={restart}>Chọn video khác</Button></div>
      : analysis?.status === 'PROCESSING' ? <div className="work-form"><Alert title="Đang phân tích video">Bạn có thể trở lại trang này để kiểm tra kết quả.</Alert>
        <Button variant="secondary" busy={pending === 'lookup'} onClick={lookup}>Kiểm tra kết quả phân tích</Button></div>
      : analysis?.status === 'FAILED' ? <div className="work-form"><Alert kind="error" title="Phân tích chưa hoàn chỉnh">{videoMessage(analysis.error_code)}</Alert>
        <div className="work-actions"><Button variant="secondary" onClick={onUseText}>Tạo công việc từ mô tả</Button>
          <Button variant="ghost" onClick={restart}>Chọn video khác</Button></div></div>
      : showResult && analysis?.metadata ? <ResultLayout className="work-form" noValidate={reviewable ? true : undefined}
        aria-label={noEvidence ? 'Kết quả phân tích video' : 'Rà soát kết quả phân tích video'} onSubmit={reviewable ? propose : undefined}>
        <h2 ref={heading} tabIndex={-1}>Kết quả phân tích video mẫu</h2>
        {(partial || noEvidence) ? <Alert title={noEvidence ? 'Không đủ bằng chứng từ video' : 'Kết quả phân tích một phần'}>
          {noEvidence && <p>Chưa có quan sát trực tiếp để tạo bản nháp công việc.</p>}
          <p id={`${id}-partial-count`}>{emptyFrames.length ? 'Có nhận xét từ' : 'Đã phân tích'} {number.format(analysis.frames.length)}{partial ? `/${number.format(partial.expected_frames)}` : ''} khung hình.</p>
          <div id={`${id}-partial-failure`}>
            {failedFrames.map((frame) => <p key={frame.id}>Khung {frame.id} ({frameTime(frame.timestamp_ms)}) chưa phân tích được. {frameFailureReason(frame.error_code)}</p>)}
            {emptyFrames.map((frame) => <p key={frame.id}>Khung {frame.id} ({frameTime(frame.timestamp_ms)}) không có quan sát được ghi nhận.</p>)}
            {partial?.frame_warnings?.map((frame) => <p key={frame.id}>Khung {frame.id} ({frameTime(frame.timestamp_ms)}) có nhận xét thiếu mô tả đã được loại bỏ.</p>)}
            {remainingFrames > 0 && <p>Còn {number.format(remainingFrames)} khung hình chưa được xử lý.</p>}
          </div>
        </Alert> : <p className="field__hint">Đã phân tích {number.format(analysis.frames.length)} khung hình.</p>}
        {noEvidence && <div className="work-actions"><Button onClick={onUseText}>Tạo công việc từ mô tả</Button></div>}
        <p className="field__hint">Các nhận xét chỉ dựa trên khung hình lấy mẫu. Âm thanh chưa được phân tích.</p>
        <dl className="ai-video-meta">
          <div><dt>Thời lượng</dt><dd>{frameTime(analysis.metadata.duration_ms)}</dd></div>
          <div><dt>Độ phân giải</dt><dd>{analysis.metadata.width} × {analysis.metadata.height} px</dd></div>
          <div><dt>Định dạng</dt><dd>{analysis.metadata.container}</dd></div>
        </dl>
        {preview && <VideoPreview url={preview} onDuration={() => {}} />}
        <p className="field__hint">Kết quả truy cập được đến {dateTimeLabel(analysis.expires_at)}.</p>
        {analysis.frames.length > 0 && <ul className="ai-video-frames" aria-label="Khung hình đã phân tích">
          {analysis.frames.map((frame) => <li key={frame.id}>{frame.id} · {frameTime(frame.timestamp_ms)}</li>)}
        </ul>}
        {analysis.synthesis_error_code && <Alert kind="error" title="Không tạo được bản nháp">{videoMessage(analysis.synthesis_error_code)}</Alert>}
        {(reviewable || analysis.observations.length > 0) && <FindingsLayout className="ai-video-fields"
          disabled={reviewable && (proposalLocked || !!analysis.synthesis_error_code || !!analysis.proposal_id) ? true : undefined}>
          {reviewable && <><legend className="sr-only">Chỉnh sửa phân tích và yêu cầu công việc</legend>
            <p className="field__hint" role="status">Đã chọn {number.format(observations.length)} quan sát, chấp thuận {number.format(approvedSuggestions.length)} gợi ý.</p></>}
          {(Object.keys(reviewGroups) as ReviewGroup[]).filter((group) => reviewable || grouped[group].length > 0).map((group) => <section key={group}
            className="ai-video-findings" aria-labelledby={`${id}-review-${group}`}>
            <h3 id={`${id}-review-${group}`}>{reviewGroups[group].label}</h3>
            {grouped[group].length === 0 && <p className="field__hint">{reviewGroups[group].empty}</p>}
            {grouped[group].map(({ item, index }) => {
              const findingId = `${id}-finding-${index}`
              const certainty = group === 'verify' && item.certainty === 'OBSERVED' ? 'UNKNOWN' : item.certainty
              return <div className="ai-video-finding" key={index}>
                <p className="field__hint">{videoCategories[item.category]}{group !== 'suggested' && ` · ${videoCertainties[certainty]}`}</p>
                <p className="ai-video-finding-text" id={findingId}>{item.description}</p>
                <p className="field__hint" id={`${findingId}-frames`}>Khung hình {item.frame_ids.map((frameId) => {
                  const frame = analysis.frames.find((candidate) => candidate.id === frameId)
                  return frame ? `${frameId} (${frameTime(frame.timestamp_ms)})` : frameId
                }).join(', ')}</p>
                {reviewable && group !== 'verify' && <label className="ai-video-consent">
                  <input type="checkbox" checked={included[index] ?? false} aria-describedby={`${findingId} ${findingId}-frames`}
                    onChange={(event) => {
                      const checked = event.target.checked
                      setIncluded((old) => old.map((value, position) => position === index ? checked : value))
                      onTouched(true)
                    }} />
                  <span>{group === 'observed' ? `Dùng quan sát ${index + 1} cho bản nháp` : `Chấp thuận gợi ý ${index + 1} làm yêu cầu`}</span>
                </label>}
              </div>
            })}
          </section>)}
          {reviewable && <section className="ai-video-findings" aria-labelledby={`${id}-requirements-heading`}>
            <h3 id={`${id}-requirements-heading`}>Yêu cầu bổ sung của quản lý</h3>
            <FormField id={`${id}-requirements`} label="Nội dung yêu cầu" hint="Bỏ chọn quan sát sai rồi ghi nội dung thay thế tại đây. Không bắt buộc, tối đa 1.200 ký tự.">
              <textarea className="input" rows={3} maxLength={videoRequirementsMaxLength} value={requirements} onChange={(event) => { setRequirements(event.target.value); onTouched(true) }} />
            </FormField>
            <FormField id={`${id}-count`} label="Số công việc mong muốn" hint="Không bắt buộc, từ 1 đến 20.">
              <Input type="number" min={1} max={20} step={1} value={taskCount} onChange={(event) => { setTaskCount(event.target.value); onTouched(true) }} />
            </FormField>
            <TaskDeadlineInput id={`${id}-deadline`} label="Thời hạn chung" value={deadline} onChange={(value) => { setDeadline(value); onTouched(true) }} />
          </section>}
          {reviewable && partial && grouped.observed.length > 0 && <label className="ai-video-consent">
            <input type="checkbox" required checked={acceptedPartial} aria-describedby={`${id}-partial-count ${id}-partial-failure`}
              onChange={(event) => { setAcceptedPartial(event.target.checked); onTouched(true) }} />
            <span>Tôi chấp nhận dùng kết quả phân tích một phần để tạo bản nháp.</span>
          </label>}
        </FindingsLayout>}
        {reviewable && !hasProposalInput && !analysis.proposal_id && <p className="field__hint">
          Cần chọn ít nhất một quan sát trực tiếp từ các khung đã phân tích.
        </p>}
        <div className="work-actions">
          {reviewable && !analysis.synthesis_error_code && !analysis.proposal_id &&
            <Button type="submit" busy={pending === 'propose'} disabled={!!pending || !availability?.enabled || !canPropose}>{proposalAttempt.current ? 'Gửi lại yêu cầu tạo bản nháp cũ' : 'Tạo bản nháp công việc'}</Button>}
          {reviewable && !hasProposalInput && !analysis.proposal_id && <Button variant="secondary" disabled={!!pending} onClick={onUseText}>Tạo công việc từ mô tả</Button>}
          {proposalAttempt.current && <Button variant="secondary" busy={pending === 'lookup'} disabled={!!pending} onClick={lookup}>Kiểm tra bản nháp trên máy chủ</Button>}
          <Button variant="ghost" disabled={!!pending} onClick={restart}>Chọn video khác</Button>
        </div>
      </ResultLayout>
      : analysisId ? <Button variant="secondary" busy={pending === 'lookup'} onClick={lookup}>Tải lại kết quả phân tích</Button>
      : <form className="work-form" noValidate aria-label="Tải video mẫu" onSubmit={submitUpload}>
        <h2>Video mẫu</h2>
        {/* biome-ignore lint/a11y/noStaticElementInteractions: Drag-and-drop supplements the keyboard-operable file picker below. */}
        <div className="ai-video-drop" onDragOver={(event) => event.preventDefault()} onDrop={drop}>
          <UploadSimpleIcon aria-hidden="true" />
          <div className="field">
            <Button variant="secondary" ref={chooseFile} disabled={uploadLocked || !availability?.enabled}
              aria-describedby={`${id}-file-hint`} onClick={() => fileInput.current?.click()}>
              {file ? 'Thay video từ máy tính' : 'Chọn video từ máy tính'}
            </Button>
            <Input type="file" aria-label="Tệp video mẫu" accept={fileAccept} ref={fileInput}
              disabled={uploadLocked || !availability?.enabled} hidden
              onChange={(event) => selectFile(event.target.files?.[0])} />
            <p id={`${id}-file-hint`} className="field__hint">Bạn cũng có thể kéo và thả một video vào đây. MP4, MOV hoặc WebM, tối đa {number.format((availability?.max_size_bytes ?? 50 * 1024 * 1024) / 1024 / 1024)} MB và {number.format(availability?.max_duration_seconds ?? 120)} giây.</p>
          </div>
        </div>
        {file && <><div className="ai-video-selected"><FileVideoIcon aria-hidden="true" /><div><strong>{file.name}</strong>
          <p className="field__hint">{number.format(file.size / 1024 / 1024)} MB · {duration === null ? 'Thời lượng sẽ được xác minh khi phân tích' : `${number.format(duration)} giây`}</p></div>
          <Button variant="ghost" disabled={!!pending} onClick={clearUpload}>Bỏ video</Button></div>
          {preview && <VideoPreview key={preview} url={preview} onDuration={(seconds) => setDuration(seconds)} />}
          {fileTooLong && <Alert kind="error">{videoMessage('VIDEO_TOO_LONG')}</Alert>}
        </>}
        {!availability?.enabled && <Alert>{videoMessage(availability?.reason)}</Alert>}
        <label className="ai-video-consent">
          <input type="checkbox" required checked={share} disabled={!file || uploadLocked}
            onChange={(event) => { setShare(event.target.checked); onTouched(true) }} />
          <span>Tôi có quyền chia sẻ các khung hình được lấy mẫu từ video này với Groq.</span>
        </label>
        <p className="field__hint">Máy chủ xử lý video tạm thời và chỉ gửi khung hình lấy mẫu đến Groq. Chọn video chưa gửi dữ liệu đi.</p>
        {availability?.enabled && <p id={`${id}-frame-limit`} className="field__hint">
          Hạn mức hiện tại cho phép tối đa {number.format(availability.max_frames_per_upload)} khung hình mỗi lần tải lên. Có thể ít hơn nếu hạn mức đang được sử dụng.
        </p>}
        <Button type="submit" busy={pending === 'upload'} aria-describedby={availability?.enabled ? `${id}-frame-limit` : undefined}
          disabled={!file || !share || !!pending || fileTooLong || !availability?.enabled}>{uploadAttempt.current ? 'Khôi phục yêu cầu phân tích' : 'Phân tích video bằng AI'}</Button>
      </form>}
    {!pending && !analysis?.proposal_id && (failure || analysis) && <section className="work-form">
      <p className="field__hint">Bạn có thể nhập và lưu công việc thủ công. Hãy kiểm tra mô tả trước khi lưu.</p>
      {manualForm([requirements.trim(), showResult && canPropose
        ? ['Quan sát video đã chọn để tham khảo', ...observations.map(item => `- ${item.frame_ids.join(', ')}: ${item.description}`)].join('\n')
        : 'Không sử dụng bằng chứng video.'].filter(Boolean).join('\n\n'))}
    </section>}
  </Card>
}

function VideoPreview({ url, onDuration }: { url: string; onDuration: (seconds: number) => void }) {
  return <video className="ai-video-preview" src={url} controls muted playsInline preload="metadata" disableRemotePlayback
    aria-label="Xem trước video mẫu" onLoadedMetadata={(event) => {
      const duration = event.currentTarget.duration
      if (Number.isFinite(duration) && duration > 0) onDuration(duration)
    }} />
}
