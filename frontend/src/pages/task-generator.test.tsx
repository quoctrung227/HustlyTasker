/** Mock component tests; root runs real UI and PostgreSQL E2E separately. */
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { act, fireEvent, render, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { MemoryRouter, useLocation, useNavigate } from 'react-router'
import { afterAll, beforeAll, beforeEach, describe, expect, it, vi } from 'vitest'
import { AppRoutes } from '../app/App'
import { AuthProvider } from '../features/auth/AuthProvider'
import { aiApi, aiKeys } from '../services/api/ai'
import type { AiAvailability, AiProposal, AiTaskPlan } from '../services/api/ai'
import { ApiError, apiClient } from '../services/api/client'
import { notificationApi } from '../services/api/collaboration'
import { authApi, tenantApi } from '../services/api/queries'
import type { Profile, User, Workspace } from '../services/api/types'
import { videoApi } from '../services/api/video-analysis'
import type { VideoAnalysis, VideoObservation } from '../services/api/video-analysis'
import { workApi, workKeys } from '../services/api/work-management'

const userId = '00000000-0000-4000-8000-000000000501'
const profileId = '00000000-0000-4000-8000-000000000502'
const workspaceId = '00000000-0000-4000-8000-000000000503'
const proposalId = '00000000-0000-4000-8000-000000000504'
const otherProfileId = '00000000-0000-4000-8000-000000000505'
const taskId = '00000000-0000-4000-8000-000000000506'
const base = `/profiles/${profileId}/workspaces/${workspaceId}/tasks`
const route = `${base}/generate`
const timestamp = new Date().toISOString()
const user: User = { id: userId, email: 'synthetic@example.test', username: 'synthetic', first_name: '', last_name: '', created_at: timestamp, email_verified: false }
const profile: Profile = { id: profileId, name: 'Nhóm mô phỏng', status: 'ACTIVE', created_at: timestamp, updated_at: timestamp }
const workspace: Workspace = { id: workspaceId, profile_id: profileId, name: 'Tháng mô phỏng', description: '', period: '2026-11-01', status: 'ACTIVE', created_at: timestamp, updated_at: timestamp }
const plan: AiTaskPlan = { contract_version: 'ai.task-plan.v1', tasks: [
  { local_ref: 'item_1', parent_ref: null, title: 'Công việc mẫu', description: 'Mô tả mẫu', priority: 'MEDIUM', proposed_deadline: null, notes: 'Ghi chú không lưu vào Task' },
  { local_ref: 'item_2', parent_ref: 'item_1', title: 'Công việc con mẫu', description: '', priority: 'LOW', proposed_deadline: null, notes: '' },
], assumptions: ['Dữ liệu giả lập'], warnings: ['Không có AI thật xử lý mô tả.'] }
const available: AiProposal = { contract_version: 'ai.v1', proposal_id: proposalId, revision: 1, scenario_id: 'task-tree-v1', status: 'AVAILABLE', mode: 'fixture_demo', generated_by_ai: false, persisted: true,
  created_at: timestamp, expires_at: new Date(Date.now() + 1800000).toISOString(), payload_expires_at: new Date(Date.now() + 604800000).toISOString(), confirmed_at: null, recovery_expires_at: null,
  payload: plan, created_tasks: null, usage: { input_tokens: 0, billable_output_tokens: 0, cost_usd: '0.000000', status: 'fixture_zero' } }
const confirmed: AiProposal = { ...available, status: 'CONFIRMED', payload: null, confirmed_at: timestamp, recovery_expires_at: new Date(Date.now() + 2592000000).toISOString(), created_tasks: { item_1: taskId, item_2: otherProfileId } }
const availability: AiAvailability = { contract_version: 'ai.v1', enabled: true, mode: 'fixture_demo', generated_by_ai: false,
  scenarios: [{ id: 'task-tree-v1', label: 'Mẫu cây công việc', brief: 'Mẫu giả lập cây công việc.' }, { id: 'subtitle-check-v1', label: 'Mẫu phụ đề', brief: 'Mẫu phụ đề.' }],
  limits: { max_brief_chars: 6000, max_tasks: 20, max_depth: 3, max_request_bytes: 32768 } }
const liveAvailability: AiAvailability = { ...availability, mode: 'openai_live', generated_by_ai: true, reason: null,
  scenarios: [], limits: { ...availability.limits, max_depth: 0 } }
const liveProposal: AiProposal = { ...available, mode: 'openai_live', scenario_id: 'openai-live-v1', generated_by_ai: true,
  provider: 'openai', model: 'gpt-5.4-mini',
  payload: { ...plan, tasks: plan.tasks.map((task) => ({ ...task, parent_ref: null, estimated_hours: 2.5 })) },
  usage: { status: 'provider_reported', cost_usd: '0.00009750', input_tokens: 150, billable_output_tokens: 75 } }
const groqAvailability: AiAvailability = { ...liveAvailability, mode: 'groq_live' }
const videoAvailability = { enabled: true, reason: null, max_size_bytes: 52428800, max_duration_seconds: 120,
  max_frames: 3, max_frames_per_upload: 1 }
const videoResult: VideoAnalysis = {
  id: otherProfileId, status: 'SUCCEEDED', created_at: timestamp, expires_at: new Date(Date.now() + 86400000).toISOString(),
  metadata: { duration_ms: 4000, width: 160, height: 90, container: 'mp4' },
  frames: [{ id: 'F1', timestamp_ms: 1250 }],
  observations: [
    { category: 'GRAPHICS', certainty: 'OBSERVED', description: 'Logo nằm góc phải.', frame_ids: ['F1'] },
    { category: 'PRODUCTION', certainty: 'INFERRED', description: 'Có thể thêm gạch nhấn vàng.', frame_ids: ['F1'] },
    { category: 'TRANSITIONS', certainty: 'UNKNOWN', description: 'Chưa đủ dữ liệu để nhận xét chuyển cảnh.', frame_ids: ['F1'] },
    { category: 'PRODUCTION', certainty: 'UNKNOWN', description: 'Chưa xác định công cụ dựng.', frame_ids: ['F1'] },
  ],
  error_code: null, proposal_id: null,
}
const verifySecondFrame: VideoObservation = { category: 'VERIFY', certainty: 'UNKNOWN', description: 'Màu chữ chờ xác minh.', frame_ids: ['F2'] }
const partialVideoResult: VideoAnalysis = {
  ...videoResult, status: 'PARTIAL',
  metadata: { duration_ms: 6000, width: 160, height: 90, container: 'mp4' },
  frames: [...videoResult.frames, { id: 'F2', timestamp_ms: 3000 }],
  observations: [...videoResult.observations, verifySecondFrame],
  partial: { expected_frames: 3, failed_frame: { id: 'F3', timestamp_ms: 4800, error_code: 'INVALID_PROVIDER_RESPONSE' } },
}
const clone = <T,>(value: T): T => JSON.parse(JSON.stringify(value)) as T
function deferred<T>() { let resolve!: (value: T) => void; const promise = new Promise<T>((done) => { resolve = done }); return { promise, resolve } }
const network = () => new ApiError(0, 'network', 'Kết nối gián đoạn.')
const show = Object.getOwnPropertyDescriptor(HTMLDialogElement.prototype, 'showModal')
const close = Object.getOwnPropertyDescriptor(HTMLDialogElement.prototype, 'close')
beforeAll(() => {
  Object.defineProperty(HTMLDialogElement.prototype, 'showModal', { configurable: true, value(this: HTMLDialogElement) { this.open = true } })
  Object.defineProperty(HTMLDialogElement.prototype, 'close', { configurable: true, value(this: HTMLDialogElement) { this.open = false; this.dispatchEvent(new Event('close')) } })
})
afterAll(() => {
  if (show) Object.defineProperty(HTMLDialogElement.prototype, 'showModal', show); else Reflect.deleteProperty(HTMLDialogElement.prototype, 'showModal')
  if (close) Object.defineProperty(HTMLDialogElement.prototype, 'close', close); else Reflect.deleteProperty(HTMLDialogElement.prototype, 'close')
})
function Position() {
  const location = useLocation(), navigate = useNavigate()
  return <><output data-testid="location">{location.pathname}{location.search}</output><button type="button" onClick={() => navigate(`/profiles/${otherProfileId}/workspaces/${workspaceId}/tasks/generate`)}>Đổi phạm vi thử nghiệm</button><button type="button" onClick={() => navigate(`${route}?proposal=${otherProfileId}`)}>Đổi đề xuất thử nghiệm</button></>
}
function renderRoute(path = route) {
  const cache = new QueryClient({ defaultOptions: { queries: { retry: false, gcTime: Infinity, refetchOnWindowFocus: false } } })
  const view = render(<QueryClientProvider client={cache}><MemoryRouter initialEntries={[path]}><Position /><AuthProvider><AppRoutes /></AuthProvider></MemoryRouter></QueryClientProvider>)
  return { cache, ...view }
}
async function open() { const view = renderRoute(); await screen.findByRole('button', { name: 'Đề xuất công việc' }); return { ...view, actions: userEvent.setup() } }
async function generate() {
  const view = await open()
  await view.actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
  await screen.findByLabelText('Tên công việc 1')
  await waitFor(() => expect(screen.getByTestId('location')).toHaveTextContent(`?proposal=${proposalId}`))
  await waitFor(() => expect(aiApi.proposal).toHaveBeenCalled())
  await waitFor(() => expect(view.cache.isFetching({ queryKey: aiKeys.proposal(userId, profileId, workspaceId, proposalId) })).toBe(0))
  return view
}
async function openConfirmation(actions: ReturnType<typeof userEvent.setup>) {
  await actions.click(screen.getByRole('button', { name: 'Kiểm tra và xác nhận' }))
  return within(await screen.findByRole('dialog', { name: 'Xác nhận tạo công việc' }))
}
beforeEach(() => {
  vi.spyOn(authApi, 'me').mockResolvedValue(user)
  vi.spyOn(authApi, 'logout').mockResolvedValue(undefined)
  vi.spyOn(notificationApi, 'unreadCount').mockResolvedValue(0)
  vi.spyOn(tenantApi, 'profile').mockImplementation(async (id) => ({ ...profile, id }))
  vi.spyOn(tenantApi, 'workspace').mockImplementation(async (id, selected) => ({ ...workspace, id: selected, profile_id: id }))
  vi.spyOn(workApi, 'capabilities').mockResolvedValue({ createWorkspace: true, manageWorkspace: true, manageTasks: true, manageLifecycle: true })
  vi.spyOn(workApi, 'tasks').mockResolvedValue({ results: [], count: 0, next: null, previous: null })
  vi.spyOn(workApi, 'createTask').mockRejectedValue(new Error('Ordinary Task API must not be used by AI confirmation.'))
  vi.spyOn(aiApi, 'availability').mockResolvedValue(clone(availability))
  vi.spyOn(aiApi, 'generate').mockResolvedValue(clone(available))
  vi.spyOn(aiApi, 'proposal').mockResolvedValue(clone(available))
  vi.spyOn(aiApi, 'confirm').mockResolvedValue(clone(confirmed))
})

describe('live Smart Task Generator UI', () => {
  it('shows the migration approval gate distinctly from demo mode', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue({ ...liveAvailability, enabled: false, reason: 'AI_MIGRATION_REQUIRED' })
    renderRoute()
    expect(await screen.findByText(/AI đang chờ cập nhật cơ sở dữ liệu/)).toBeVisible()
    expect(screen.queryByText(/Bản mô phỏng/)).not.toBeInTheDocument()
    expect(aiApi.generate).not.toHaveBeenCalled()
  })

  it('confirms selected edited hours and reads the persisted estimate from the Task', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(liveAvailability)
    vi.mocked(aiApi.generate).mockResolvedValue(liveProposal)
    vi.mocked(aiApi.proposal).mockResolvedValue(liveProposal)
    vi.mocked(aiApi.confirm).mockResolvedValue({ ...liveProposal, status: 'CONFIRMED', payload: null,
      confirmed_at: confirmed.confirmed_at, recovery_expires_at: confirmed.recovery_expires_at, created_tasks: { item_1: taskId } })
    const loadTask = vi.spyOn(workApi, 'task').mockResolvedValue({ id: taskId, workspace_id: workspaceId, parent_id: null,
      title: 'Công việc đã sửa', description: null, status: 'PENDING', priority: 'MEDIUM', deadline: null, estimated_hours: '3.50',
      active_assignment: null, can_start: false, can_submit: false, created_at: timestamp, updated_at: timestamp })
    renderRoute()
    const actions = userEvent.setup()
    const trigger = await screen.findByRole('button', { name: 'AI tạo đề xuất' })
    await actions.click(trigger)
    expect(screen.getByLabelText('Mô tả yêu cầu (bắt buộc)')).toHaveAttribute('aria-invalid', 'true')
    expect(screen.getByRole('alert').parentElement).toHaveFocus()
    expect(aiApi.generate).not.toHaveBeenCalled()
    fireEvent.change(screen.getByLabelText('Mô tả yêu cầu (bắt buộc)'), { target: { value: 'Kiểm tra phụ đề.' } })
    fireEvent.change(screen.getByLabelText('Số công việc mong muốn'), { target: { value: '2' } })
    await actions.click(trigger)
    expect(aiApi.generate).toHaveBeenCalledWith(profileId, workspaceId, { brief: 'Kiểm tra phụ đề.', task_count: 2 }, expect.any(String), expect.any(AbortSignal))
    const title = await screen.findByLabelText('Tên công việc 1')
    const estimate = screen.getByLabelText('Số giờ ước tính 1')
    expect(estimate).toHaveValue('2,5')
    fireEvent.change(estimate, { target: { value: '3,251' } })
    await actions.click(screen.getByRole('button', { name: 'Kiểm tra và xác nhận' }))
    expect(estimate).toHaveAttribute('aria-invalid', 'true')
    expect(estimate).toHaveValue('3,251')
    expect(screen.getByRole('alert').parentElement).toHaveFocus()
    await actions.click(screen.getByRole('link', { name: 'Nhập từ 0,01 đến 1.000 giờ, tối đa 2 chữ số thập phân.' }))
    expect(estimate).toHaveFocus()
    fireEvent.change(estimate, { target: { value: '3,25' } })
    fireEvent.change(title, { target: { value: 'Công việc đã sửa' } })
    await actions.click(screen.getByRole('checkbox', { name: 'Lưu công việc 2 khi xác nhận' }))
    const dialog = await openConfirmation(actions)
    expect(dialog.getByText('Công việc đã sửa')).toBeVisible()
    expect(dialog.getByText('Ước tính: 3,25 giờ')).toBeVisible()
    expect(dialog.queryByText('Công việc con mẫu')).not.toBeInTheDocument()
    expect(aiApi.confirm).not.toHaveBeenCalled()
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    expect(vi.mocked(aiApi.confirm).mock.calls[0]?.[3].payload.tasks).toEqual([
      expect.objectContaining({ local_ref: 'item_1', title: 'Công việc đã sửa', proposed_deadline: null, parent_ref: null, estimated_hours: '3.25' }),
    ])
    expect(await screen.findByText('Đã lưu: 3,5 giờ')).toBeVisible()
    expect(loadTask).toHaveBeenCalledWith(profileId, workspaceId, taskId, expect.any(AbortSignal))
    expect(workApi.createTask).not.toHaveBeenCalled()
  })

  it('sends null when an estimate is cleared', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(liveAvailability)
    vi.mocked(aiApi.proposal).mockResolvedValue(liveProposal)
    vi.mocked(aiApi.confirm).mockResolvedValue({ ...liveProposal, status: 'CONFIRMED', payload: null,
      confirmed_at: confirmed.confirmed_at, recovery_expires_at: confirmed.recovery_expires_at, created_tasks: { item_1: taskId } })
    vi.spyOn(workApi, 'task').mockResolvedValue({ id: taskId, workspace_id: workspaceId, parent_id: null,
      title: 'Công việc mẫu', description: null, status: 'PENDING', priority: 'MEDIUM', deadline: null, estimated_hours: null,
      active_assignment: null, can_start: false, can_submit: false, created_at: timestamp, updated_at: timestamp })
    renderRoute(`${route}?proposal=${proposalId}`)
    const actions = userEvent.setup()
    await actions.clear(await screen.findByLabelText('Số giờ ước tính 1'))
    await actions.click(screen.getByRole('checkbox', { name: 'Lưu công việc 2 khi xác nhận' }))
    const dialog = await openConfirmation(actions)
    expect(dialog.getByText('Chưa có số giờ ước tính')).toBeVisible()
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    await screen.findByRole('heading', { name: 'Đã tạo công việc' })
    expect(vi.mocked(aiApi.confirm).mock.calls[0]?.[3].payload.tasks).toEqual([
      expect.objectContaining({ local_ref: 'item_1', estimated_hours: null }),
    ])
  })

  it('closes a live proposal only after explicit rejection without creating a Task', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(liveAvailability)
    vi.mocked(aiApi.proposal).mockResolvedValue(liveProposal)
    const reject = vi.spyOn(aiApi, 'reject').mockResolvedValue({ ...liveProposal, status: 'REJECTED', payload: null })
    renderRoute(`${route}?proposal=${proposalId}`)
    await screen.findByLabelText('Tên công việc 1')
    const actions = userEvent.setup()
    await actions.click(screen.getByRole('button', { name: 'Loại bỏ đề xuất' }))
    expect(reject).not.toHaveBeenCalled()
    await actions.click(within(screen.getByRole('dialog', { name: 'Loại bỏ đề xuất' })).getByRole('button', { name: 'Xác nhận loại bỏ' }))
    expect(await screen.findByRole('heading', { name: 'Đề xuất đã bị loại bỏ' })).toBeVisible()
    expect(reject).toHaveBeenCalledWith(profileId, workspaceId, proposalId, 1, expect.any(AbortSignal))
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })
})

describe('video reference generator UI', () => {
  it('recovers an explicitly consented upload and separates evidence from approved suggestions and manager requirements', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const upload = vi.spyOn(videoApi, 'analyze').mockRejectedValueOnce(network()).mockResolvedValueOnce(videoResult)
    const groqProposal: AiProposal = { ...liveProposal, mode: 'groq_live', scenario_id: 'groq-live-v1', provider: 'groq', model: 'openai/gpt-oss-120b' }
    const propose = vi.spyOn(videoApi, 'propose').mockResolvedValue(groqProposal)
    vi.mocked(aiApi.proposal).mockResolvedValue(groqProposal)
    const actions = userEvent.setup()
    renderRoute()
    const button = await screen.findByRole('button', { name: 'Phân tích video bằng AI' })
    expect(button).toHaveAccessibleDescription(/tối đa 1 khung hình mỗi lần tải lên/)
    const file = new File(['synthetic video'], 'video-mau.mp4', { type: 'video/mp4' })
    await actions.upload(screen.getByLabelText('Tệp video mẫu'), file)
    expect(button).toBeDisabled()
    expect(upload).not.toHaveBeenCalled()
    await actions.click(screen.getByRole('checkbox', { name: /Tôi có quyền chia sẻ/ }))
    await actions.click(button)
    const recover = await screen.findByRole('button', { name: 'Khôi phục yêu cầu phân tích' })
    expect(upload).toHaveBeenCalledTimes(1)
    await actions.click(recover)
    await screen.findByRole('heading', { name: 'Kết quả phân tích video mẫu' })
    expect(screen.getByText('Đã phân tích 1 khung hình.')).toBeVisible()
    expect(upload.mock.calls[0]?.slice(0, 4)).toEqual(upload.mock.calls[1]?.slice(0, 4))
    expect(screen.getByText('F1 · 00:01,250')).toBeVisible()
    expect(propose).not.toHaveBeenCalled()
    const observed = within(screen.getByRole('region', { name: 'Quan sát từ video mẫu' }))
    const suggestion = within(screen.getByRole('region', { name: 'Gợi ý kỹ thuật dựng' }))
    const verify = within(screen.getByRole('region', { name: 'Nội dung cần xác minh' }))
    expect(verify.getByText('Chưa đủ dữ liệu để nhận xét chuyển cảnh.')).toBeVisible()
    expect(verify.getByText('Chưa xác định công cụ dựng.')).toBeVisible()
    expect(verify.queryByRole('checkbox')).not.toBeInTheDocument()
    const include = observed.getByRole('checkbox', { name: 'Dùng quan sát 1 cho bản nháp' })
    const approve = suggestion.getByRole('checkbox', { name: 'Chấp thuận gợi ý 2 làm yêu cầu' })
    const draft = screen.getByRole('button', { name: 'Tạo bản nháp công việc' })
    expect(include).toBeChecked()
    expect(approve).not.toBeChecked()
    await actions.click(include)
    expect(draft).toBeDisabled()
    await actions.click(approve)
    expect(draft).toBeDisabled()
    expect(screen.getByRole('button', { name: 'Tạo công việc từ mô tả' })).toBeVisible()
    await actions.click(include)
    expect(draft).toBeEnabled()
    expect(screen.getByText('Đã chọn 1 quan sát, chấp thuận 1 gợi ý.')).toBeVisible()
    const manager = within(screen.getByRole('region', { name: 'Yêu cầu bổ sung của quản lý' }))
    await actions.type(manager.getByLabelText('Nội dung yêu cầu'), 'Giữ màu nền.')
    await actions.click(draft)
    expect(await screen.findByLabelText('Tên công việc 1')).toBeVisible()
    expect(propose).toHaveBeenCalledWith(profileId, workspaceId, videoResult.id, {
      observations: [videoResult.observations[0]], approved_suggestions: [1], requirements: 'Giữ màu nền.',
    }, expect.any(String), expect.any(AbortSignal))
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })

  it('keeps the video evidence and brief editable when synthesis exceeds the input budget', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const lookup = vi.spyOn(videoApi, 'analysis').mockResolvedValue(videoResult)
    const groqProposal: AiProposal = { ...liveProposal, mode: 'groq_live', scenario_id: 'groq-live-v1', provider: 'groq', model: 'openai/gpt-oss-120b' }
    const propose = vi.spyOn(videoApi, 'propose')
      .mockRejectedValueOnce(new ApiError(400, 'validation', 'Too large', {}, null, 'INPUT_TOO_LARGE'))
      .mockResolvedValueOnce(groqProposal)
    vi.mocked(aiApi.proposal).mockResolvedValue(groqProposal)
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    const draft = await screen.findByRole('button', { name: 'Tạo bản nháp công việc' })
    const observation = screen.getByRole('checkbox', { name: 'Dùng quan sát 1 cho bản nháp' })
    const suggestion = screen.getByRole('checkbox', { name: 'Chấp thuận gợi ý 2 làm yêu cầu' })
    const brief = screen.getByLabelText('Nội dung yêu cầu')
    await actions.click(suggestion)
    await actions.type(brief, 'Giữ bố cục bên phải.')
    await actions.click(draft)
    const feedback = await screen.findByText(/Nội dung tạo bản nháp vượt giới hạn/)
    expect(feedback.closest('[role="alert"]')).toBeVisible()
    expect(feedback.closest('.form-summary')).toHaveFocus()
    expect(observation).toBeChecked()
    expect(suggestion).toBeChecked()
    expect(brief).toHaveValue('Giữ bố cục bên phải.')
    expect(propose).toHaveBeenCalledOnce()
    expect(lookup).toHaveBeenCalledOnce()
    await actions.click(screen.getByRole('button', { name: 'Tạo công việc thủ công' }))
    const manual = within(screen.getByRole('dialog'))
    expect(manual.getByLabelText('Mô tả')).toHaveValue(
      `Giữ bố cục bên phải.\n\nQuan sát video đã chọn để tham khảo\n- ${videoResult.observations[0]?.frame_ids.join(', ')}: ${videoResult.observations[0]?.description}`,
    )
    expect(workApi.createTask).not.toHaveBeenCalled()
    await actions.click(manual.getByRole('button', { name: 'Hủy' }))
    await actions.click(suggestion)
    await actions.clear(brief)
    await actions.type(brief, 'Giữ bố cục.')
    await actions.click(draft)
    expect(await screen.findByLabelText('Tên công việc 1')).toBeVisible()
    expect(propose).toHaveBeenLastCalledWith(profileId, workspaceId, videoResult.id, {
      observations: [videoResult.observations[0]], requirements: 'Giữ bố cục.',
    }, expect.any(String), expect.any(AbortSignal))
    expect(propose.mock.calls[1]?.[4]).not.toBe(propose.mock.calls[0]?.[4])
  })

  it('requires explicit partial acceptance and a retained observation before creating a draft', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const lookup = vi.spyOn(videoApi, 'analysis').mockResolvedValue(partialVideoResult)
    const groqProposal: AiProposal = { ...liveProposal, mode: 'groq_live', scenario_id: 'groq-live-v1', provider: 'groq', model: 'openai/gpt-oss-120b' }
    const propose = vi.spyOn(videoApi, 'propose').mockResolvedValue(groqProposal)
    vi.mocked(aiApi.proposal).mockResolvedValue(groqProposal)
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    const heading = await screen.findByRole('heading', { name: 'Kết quả phân tích video mẫu' })
    expect(heading).toHaveFocus()
    expect(screen.getByText('Đã phân tích 2/3 khung hình.')).toBeVisible()
    expect(screen.getByText('Khung F3 (00:04,800) chưa phân tích được. Dịch vụ AI trả dữ liệu không hợp lệ.')).toBeVisible()
    const verify = within(screen.getByRole('region', { name: 'Nội dung cần xác minh' }))
    expect(verify.getByText('Màu chữ chờ xác minh.')).toBeVisible()
    expect(verify.queryByRole('checkbox')).not.toBeInTheDocument()
    expect(within(screen.getByRole('list', { name: 'Khung hình đã phân tích' })).getAllByRole('listitem')).toHaveLength(2)
    const consent = screen.getByRole('checkbox', { name: 'Tôi chấp nhận dùng kết quả phân tích một phần để tạo bản nháp.' })
    const draft = screen.getByRole('button', { name: 'Tạo bản nháp công việc' })
    expect(consent).not.toBeChecked()
    expect(draft).toBeDisabled()
    fireEvent.submit(screen.getByRole('form', { name: 'Rà soát kết quả phân tích video' }))
    expect(propose).not.toHaveBeenCalled()
    await actions.click(consent)
    const useObservation = screen.getByRole('checkbox', { name: 'Dùng quan sát 1 cho bản nháp' })
    await actions.click(useObservation)
    await actions.click(screen.getByRole('checkbox', { name: 'Chấp thuận gợi ý 2 làm yêu cầu' }))
    await actions.type(screen.getByLabelText('Nội dung yêu cầu'), 'Giữ màu nền.')
    expect(draft).toBeDisabled()
    await actions.click(useObservation)
    expect(draft).toBeEnabled()
    await actions.click(draft)
    expect(await screen.findByLabelText('Tên công việc 1')).toBeVisible()
    expect(propose).toHaveBeenCalledExactlyOnceWith(profileId, workspaceId, videoResult.id, {
      observations: [videoResult.observations[0]], approved_suggestions: [1], requirements: 'Giữ màu nền.', accept_partial: true,
    }, expect.any(String), expect.any(AbortSignal))
    expect(lookup).toHaveBeenCalledOnce()
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })

  it('shows the quota wait and never submits a second upload while the first is pending', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const pending = deferred<ApiError>()
    const analyze = vi.spyOn(videoApi, 'analyze').mockImplementationOnce(async () => { throw await pending.promise })
    const actions = userEvent.setup()
    renderRoute()
    const button = await screen.findByRole('button', { name: 'Phân tích video bằng AI' })
    await actions.upload(screen.getByLabelText('Tệp video mẫu'), new File(['mô phỏng'], 'video.mp4', { type: 'video/mp4' }))
    await actions.click(screen.getByRole('checkbox', { name: /Tôi có quyền chia sẻ/ }))
    const form = screen.getByRole('form', { name: 'Tải video mẫu' })
    fireEvent.submit(form)
    fireEvent.submit(form)
    expect(button).toBeDisabled()
    expect(screen.getByText('Đang tải video và phân tích các khung hình…')).toBeVisible()
    expect(analyze).toHaveBeenCalledTimes(1)
    await act(async () => pending.resolve(new ApiError(429, 'throttled', 'Hạn mức', {}, 42, 'RATE_LIMITED')))
    expect(await screen.findByText('Đã đạt hạn mức AI. Hãy chờ ít nhất 42 giây.')).toBeVisible()
    expect(screen.getByRole('button', { name: 'Phân tích video bằng AI' })).toBeEnabled()
    expect(analyze).toHaveBeenCalledTimes(1)
  })

  it('shows all recorded frame failures and requires consent for the surviving observation', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const firstFailure = { id: 'F1', timestamp_ms: 0, error_code: 'INVALID_PROVIDER_RESPONSE' }
    const lastFailure = { id: 'F3', timestamp_ms: 4800, error_code: 'RATE_LIMITED' }
    vi.spyOn(videoApi, 'analysis').mockResolvedValue({
      ...partialVideoResult,
      frames: [{ id: 'F2', timestamp_ms: 3000 }],
      observations: [{ category: 'GRAPHICS', certainty: 'OBSERVED', description: 'Ba thanh màu san hô.', frame_ids: ['F2'] }],
      partial: { expected_frames: 3, failed_frame: firstFailure, failed_frames: [firstFailure, lastFailure] },
    })
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    const consent = await screen.findByRole('checkbox', { name: /Tôi chấp nhận dùng kết quả/ })
    const draft = screen.getByRole('button', { name: 'Tạo bản nháp công việc' })
    expect(consent).toHaveAccessibleDescription(/Đã phân tích 1\/3 khung hình.*Khung F1.*Khung F3/)
    expect(screen.getByText('Khung F1 (00:00,000) chưa phân tích được. Dịch vụ AI trả dữ liệu không hợp lệ.')).toBeVisible()
    expect(screen.getByText('Khung F3 (00:04,800) chưa phân tích được. Lượt phân tích đã chạm hạn mức AI.')).toBeVisible()
    expect(screen.queryByText(/khung hình chưa được xử lý/)).not.toBeInTheDocument()
    const successes = within(screen.getByRole('list', { name: 'Khung hình đã phân tích' })).getAllByRole('listitem')
    expect(successes).toHaveLength(1)
    expect(successes[0]).toHaveTextContent('F2 · 00:03,000')
    expect(draft).toBeDisabled()
    await actions.click(consent)
    expect(draft).toBeEnabled()
  })

  it('offers text generation with no submission when the surviving video evidence needs verification', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    vi.spyOn(videoApi, 'analysis').mockResolvedValue({ ...partialVideoResult, status: 'NO_EVIDENCE', observations: [verifySecondFrame] })
    const propose = vi.spyOn(videoApi, 'propose')
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    const heading = await screen.findByRole('heading', { name: 'Kết quả phân tích video mẫu' })
    expect(heading).toHaveFocus()
    expect(screen.getByText('Không đủ bằng chứng từ video')).toBeVisible()
    expect(screen.getByText('Màu chữ chờ xác minh.')).toBeVisible()
    expect(screen.queryByRole('button', { name: 'Tạo bản nháp công việc' })).not.toBeInTheDocument()
    expect(screen.queryByRole('checkbox', { name: /Tôi chấp nhận dùng kết quả/ })).not.toBeInTheDocument()
    await actions.click(screen.getByRole('button', { name: 'Tạo công việc từ mô tả' }))
    expect(await screen.findByLabelText('Mô tả yêu cầu (bắt buộc)')).toBeVisible()
    expect(screen.getByRole('button', { name: 'Dùng mô tả văn bản' })).toHaveFocus()
    expect(propose).not.toHaveBeenCalled()
    expect(aiApi.generate).not.toHaveBeenCalled()
  })

  it('shows an empty frame beside usable findings without reporting the frame as an error', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const empty = { id: 'F3', timestamp_ms: 4800 }
    vi.spyOn(videoApi, 'analysis').mockResolvedValue({ ...partialVideoResult, no_evidence_frames: [empty],
      partial: { expected_frames: 3 } })
    renderRoute(`${route}?analysis=${videoResult.id}`)
    expect(await screen.findByText('Khung F3 (00:04,800) không có quan sát được ghi nhận.')).toBeVisible()
    expect(screen.getByText('Có nhận xét từ 2/3 khung hình.')).toBeVisible()
    expect(screen.queryByText(/chưa phân tích được|chưa được xử lý/)).not.toBeInTheDocument()
    const consent = screen.getByRole('checkbox', { name: 'Tôi chấp nhận dùng kết quả phân tích một phần để tạo bản nháp.' })
    expect(consent).toHaveAccessibleDescription(/Có nhận xét từ 2\/3 khung hình.*F3/)
    expect(screen.getByRole('button', { name: 'Tạo bản nháp công việc' })).toBeDisabled()
  })

  it('shows a discarded finding warning with full frame coverage and requires consent', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    vi.spyOn(videoApi, 'analysis').mockResolvedValue({ ...videoResult, status: 'PARTIAL', partial: { expected_frames: 1,
      frame_warnings: [{ id: 'F1', timestamp_ms: 1250, error_code: 'INVALID_OBSERVATION_DESCRIPTION' }],
    } })
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    expect(await screen.findByText('Khung F1 (00:01,250) có nhận xét thiếu mô tả đã được loại bỏ.')).toBeVisible()
    expect(screen.getByText('Đã phân tích 1/1 khung hình.')).toBeVisible()
    expect(screen.queryByText(/chưa phân tích được|chưa được xử lý/)).not.toBeInTheDocument()
    expect(screen.getByText('Logo nằm góc phải.')).toBeVisible()
    const consent = screen.getByRole('checkbox', { name: 'Tôi chấp nhận dùng kết quả phân tích một phần để tạo bản nháp.' })
    const draft = screen.getByRole('button', { name: 'Tạo bản nháp công việc' })
    expect(consent).toHaveAccessibleDescription(/Đã phân tích 1\/1 khung hình.*F1.*thiếu mô tả/)
    expect(draft).toBeDisabled()
    await actions.click(consent)
    expect(draft).toBeEnabled()
  })

  it('allows text fallback after an upload with no observations', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    vi.spyOn(videoApi, 'analyze').mockResolvedValue({ ...videoResult, status: 'NO_EVIDENCE', frames: [], observations: [],
      no_evidence_frames: videoResult.frames, partial: { expected_frames: 1 } })
    const propose = vi.spyOn(videoApi, 'propose')
    const actions = userEvent.setup()
    renderRoute()
    await screen.findByRole('button', { name: 'Phân tích video bằng AI' })
    await actions.upload(screen.getByLabelText('Tệp video mẫu'), new File(['mô phỏng'], 'video.mp4', { type: 'video/mp4' }))
    await actions.click(screen.getByRole('checkbox', { name: 'Tôi có quyền chia sẻ các khung hình được lấy mẫu từ video này với Groq.' }))
    await actions.click(screen.getByRole('button', { name: 'Phân tích video bằng AI' }))
    expect(await screen.findByText('Không đủ bằng chứng từ video')).toBeVisible()
    expect(screen.getByText('Có nhận xét từ 0/1 khung hình.')).toBeVisible()
    expect(screen.getByText('Khung F1 (00:01,250) không có quan sát được ghi nhận.')).toBeVisible()
    await actions.click(screen.getByRole('button', { name: 'Tạo công việc thủ công' }))
    const manual = within(screen.getByRole('dialog'))
    expect(manual.getByLabelText('Mô tả')).toHaveValue('Không sử dụng bằng chứng video.')
    await actions.type(manual.getByLabelText(/Tên công việc/), 'Công việc thủ công')
    await actions.click(manual.getByRole('button', { name: 'Tạo công việc' }))
    expect(workApi.createTask).toHaveBeenCalledTimes(1)
    await actions.click(manual.getByRole('button', { name: 'Hủy' }))
    expect(screen.queryByRole('button', { name: 'Tạo bản nháp công việc' })).not.toBeInTheDocument()
    await actions.click(screen.getByRole('button', { name: 'Tạo công việc từ mô tả' }))
    expect(await screen.findByLabelText('Mô tả yêu cầu (bắt buộc)')).toBeVisible()
    expect(propose).not.toHaveBeenCalled()
    expect(aiApi.generate).not.toHaveBeenCalled()
  })

  it('keeps text generation available when video is disabled and only GETs an expired linked result', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue({ ...videoAvailability, enabled: false, reason: 'VIDEO_DECODER_UNAVAILABLE' })
    const lookup = vi.spyOn(videoApi, 'analysis').mockResolvedValue({ ...videoResult, status: 'EXPIRED', metadata: null, frames: [], observations: [] })
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    expect(await screen.findByText('Phân tích đã hết hạn')).toBeVisible()
    expect(lookup).toHaveBeenCalledOnce()
    expect(screen.queryByRole('button', { name: 'Tạo bản nháp công việc' })).not.toBeInTheDocument()
    await actions.click(screen.getByRole('button', { name: 'Dùng mô tả văn bản' }))
    expect(await screen.findByLabelText('Mô tả yêu cầu (bắt buộc)')).toBeVisible()
  })

  it('clears recovery controls after a GET reveals a terminal synthesis error', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue(groqAvailability)
    vi.spyOn(videoApi, 'availability').mockResolvedValue(videoAvailability)
    const lookup = vi.spyOn(videoApi, 'analysis').mockResolvedValueOnce(videoResult)
      .mockResolvedValueOnce({ ...videoResult, synthesis_error_code: 'PROVIDER_TIMEOUT' })
    const propose = vi.spyOn(videoApi, 'propose').mockRejectedValueOnce(network())
    const actions = userEvent.setup()
    renderRoute(`${route}?analysis=${videoResult.id}`)
    await actions.click(await screen.findByRole('button', { name: 'Tạo bản nháp công việc' }))
    expect(await screen.findByRole('button', { name: 'Gửi lại yêu cầu tạo bản nháp cũ' })).toBeVisible()
    await actions.click(screen.getByRole('button', { name: 'Kiểm tra bản nháp trên máy chủ' }))
    expect(await screen.findByText('Không tạo được bản nháp')).toBeVisible()
    expect(screen.queryByRole('button', { name: 'Gửi lại yêu cầu tạo bản nháp cũ' })).not.toBeInTheDocument()
    expect(screen.queryByRole('button', { name: 'Tạo bản nháp công việc' })).not.toBeInTheDocument()
    expect(lookup).toHaveBeenCalledTimes(2)
    expect(propose).toHaveBeenCalledOnce()
  })
})

describe('fixture Smart Task Generator UI', () => {
  it('shows manager AI entry alongside ordinary manual creation', async () => {
    renderRoute(base)
    expect(await screen.findByRole('button', { name: 'Tạo công việc' })).toBeVisible()
    expect(await screen.findByRole('link', { name: 'Tạo công việc bằng AI' })).toHaveAttribute('href', route)
  })
  it('keeps entry and direct route read-only for a Viewer', async () => {
    vi.mocked(workApi.capabilities).mockResolvedValue({ createWorkspace: false, manageWorkspace: false, manageTasks: false, manageLifecycle: false })
    renderRoute()
    expect(await screen.findByText(/Chức năng đề xuất chỉ dành/)).toBeVisible()
    expect(aiApi.availability).not.toHaveBeenCalled()
    expect(aiApi.generate).not.toHaveBeenCalled()
    expect(screen.queryByRole('button', { name: 'Đề xuất công việc' })).not.toBeInTheDocument()
  })
  it('shows an honest disabled state without a generation request', async () => {
    vi.mocked(aiApi.availability).mockResolvedValue({ ...availability, enabled: false })
    renderRoute()
    expect(await screen.findByText('Bản mô phỏng chưa khả dụng')).toBeVisible()
    expect(screen.queryByRole('button', { name: 'Đề xuất công việc' })).not.toBeInTheDocument()
    expect(aiApi.generate).not.toHaveBeenCalled()
  })
  it('keeps the generator behind the existing authentication guard', async () => {
    vi.mocked(authApi.me).mockRejectedValue(new ApiError(403, 'forbidden', 'Đăng nhập lại.'))
    renderRoute()
    expect(await screen.findByRole('button', { name: 'Đăng nhập' })).toBeVisible()
    expect(aiApi.generate).not.toHaveBeenCalled()
  })
  it.each(['a'.repeat(6001), 'Nội dung\0không hợp lệ', '\uD800'])('rejects invalid optional synthetic brief before HTTP', async (brief) => {
    const { actions } = await open()
    fireEvent.change(screen.getByLabelText('Mô tả yêu cầu giả lập'), { target: { value: brief } })
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    expect(aiApi.generate).not.toHaveBeenCalled()
    expect(screen.getByLabelText('Mô tả yêu cầu giả lập')).toHaveAttribute('aria-invalid', 'true')
    expect(screen.getByRole('alert').parentElement).toHaveFocus()
  })
  it('generates only after a click and previews real contract fields without Task creation', async () => {
    const { actions } = await open()
    await actions.type(screen.getByLabelText('Mô tả yêu cầu giả lập'), 'Yêu cầu mô phỏng')
    expect(aiApi.generate).not.toHaveBeenCalled()
    expect(screen.getByText(/Kết quả là mẫu cố định/)).toBeVisible()
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    expect(await screen.findByLabelText('Tên công việc 1')).toHaveValue('Công việc mẫu')
    expect(screen.getByLabelText('Tên công việc 2')).toHaveValue('Công việc con mẫu')
    expect(aiApi.generate).toHaveBeenCalledExactlyOnceWith(profileId, workspaceId, { scenario_id: 'task-tree-v1', brief: 'Yêu cầu mô phỏng' }, expect.any(String), expect.any(AbortSignal))
    await waitFor(() => expect(screen.getByTestId('location')).toHaveTextContent(`?proposal=${proposalId}`))
    expect(aiApi.confirm).not.toHaveBeenCalled()
    expect(workApi.createTask).not.toHaveBeenCalled()
  })
  it('blocks rapid duplicate generate and preserves the original body/key for explicit recovery', async () => {
    const waiting = deferred<AiProposal>()
    vi.mocked(aiApi.generate).mockReturnValueOnce(waiting.promise)
    const { actions } = await open()
    const button = screen.getByRole('button', { name: 'Đề xuất công việc' })
    await actions.click(button)
    fireEvent.submit(screen.getByRole('form', { name: 'Yêu cầu đề xuất công việc' }))
    expect(button).toBeDisabled()
    expect(aiApi.generate).toHaveBeenCalledOnce()
    await act(async () => waiting.resolve(clone(available)))
    expect(await screen.findByLabelText('Tên công việc 1')).toBeVisible()
  })
  it('does not automatically retry an ambiguous generate; explicit recovery reuses the exact key/body', async () => {
    vi.mocked(aiApi.generate).mockRejectedValueOnce(network()).mockResolvedValueOnce(clone(available))
    const { actions } = await open()
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    const retry = await screen.findByRole('button', { name: 'Khôi phục đề xuất' })
    expect(aiApi.generate).toHaveBeenCalledOnce()
    await actions.click(retry)
    expect(await screen.findByLabelText('Tên công việc 1')).toBeVisible()
    expect(vi.mocked(aiApi.generate).mock.calls[1]?.slice(0, 4)).toEqual(vi.mocked(aiApi.generate).mock.calls[0]?.slice(0, 4))
  })
  it('edits the payload locally, displays the exact frozen confirmation and invalidates only this Workspace', async () => {
    const { actions, cache } = await generate()
    const sibling = workKeys.scope(otherProfileId, workspaceId)
    cache.setQueryData([...sibling, 'tasks'], { private: 'other tenant fixture' })
    cache.setQueryData([...workKeys.scope(profileId, workspaceId), 'tasks'], { old: true })
    await actions.clear(screen.getByLabelText('Tên công việc 1')); await actions.type(screen.getByLabelText('Tên công việc 1'), 'Tên đã sửa')
    await actions.selectOptions(screen.getByLabelText('Độ ưu tiên 1'), 'HIGH')
    expect(screen.getByRole('combobox', { name: 'Độ ưu tiên 1' })).toHaveValue('HIGH')
    const deadline = within(screen.getByRole('group', { name: 'Thời hạn 1' }))
    await actions.type(deadline.getByLabelText('Ngày (dd/mm/yyyy)'), '09/02/2027')
    await actions.selectOptions(deadline.getByLabelText('Giờ (00–23)'), '10')
    await actions.selectOptions(deadline.getByLabelText('Phút (00–59)'), '30')
    const dialog = await openConfirmation(actions)
    expect(dialog.getByText('Tên đã sửa', { exact: true })).toBeVisible()
    expect(aiApi.confirm).not.toHaveBeenCalled()
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    const call = vi.mocked(aiApi.confirm).mock.calls[0]
    expect(call?.slice(0, 3)).toEqual([profileId, workspaceId, proposalId])
    expect(call?.[3].payload.tasks[0]).toMatchObject({ title: 'Tên đã sửa', priority: 'HIGH', notes: plan.tasks[0]?.notes,
      proposed_deadline: new Date(2027, 1, 9, 10, 30).toISOString() })
    expect(call?.[3].confirmed).toBe(true)
    expect(workApi.createTask).not.toHaveBeenCalled()
    expect(cache.getQueryState([...sibling, 'tasks'])?.isInvalidated).toBe(false)
    expect(cache.getQueryState([...workKeys.scope(profileId, workspaceId), 'tasks'])?.isInvalidated).toBe(true)
    expect(screen.queryByLabelText('Tên công việc 1')).not.toBeInTheDocument()
  })
  it('validates edited fields before offering confirmation', async () => {
    const { actions } = await generate()
    fireEvent.change(screen.getByLabelText('Tên công việc 1'), { target: { value: ' ' } })
    await actions.click(screen.getByRole('button', { name: 'Kiểm tra và xác nhận' }))
    expect(screen.getByLabelText('Tên công việc 1')).toHaveAttribute('aria-invalid', 'true')
    expect(screen.queryByRole('dialog', { name: 'Xác nhận tạo công việc' })).not.toBeInTheDocument()
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })
  it('blocks duplicate confirm while a single atomic request is pending', async () => {
    const waiting = deferred<AiProposal>()
    vi.mocked(aiApi.confirm).mockReturnValueOnce(waiting.promise)
    const { actions } = await generate()
    const dialog = await openConfirmation(actions)
    const submit = dialog.getByRole('button', { name: 'Xác nhận tạo công việc' })
    await actions.click(submit); fireEvent.click(submit)
    expect(aiApi.confirm).toHaveBeenCalledOnce()
    expect(submit).toBeDisabled()
    await act(async () => waiting.resolve(clone(confirmed)))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
  })
  it('cancels a slower restoration GET before confirmation so consumed payload cannot return to cache', async () => {
    const waiting = deferred<AiProposal>()
    vi.mocked(aiApi.proposal).mockReturnValueOnce(waiting.promise)
    const { actions, cache } = await open()
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    await screen.findByLabelText('Tên công việc 1')
    await waitFor(() => expect(aiApi.proposal).toHaveBeenCalledOnce())
    const restoreSignal = vi.mocked(aiApi.proposal).mock.calls[0]?.[3]
    const dialog = await openConfirmation(actions)
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    expect(restoreSignal?.aborted).toBe(true)
    await act(async () => waiting.resolve(clone(available)))
    expect(cache.getQueryData<AiProposal>(aiKeys.proposal(userId, profileId, workspaceId, proposalId))?.payload).toBeNull()
    expect(screen.queryByLabelText('Tên công việc 1')).not.toBeInTheDocument()
  })
  it('reconciles a lost confirmation with GET and never blindly resubmits', async () => {
    let committed = false
    vi.mocked(aiApi.proposal).mockImplementation(async () => clone(committed ? confirmed : available))
    vi.mocked(aiApi.confirm).mockImplementationOnce(async () => { committed = true; throw network() })
    const { actions } = await generate()
    const dialog = await openConfirmation(actions)
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    expect(aiApi.confirm).toHaveBeenCalledOnce()
    expect(aiApi.proposal).toHaveBeenCalledWith(profileId, workspaceId, proposalId, expect.any(AbortSignal))
  })
  it('only offers explicit same-key confirmation replay after GET reports AVAILABLE', async () => {
    vi.mocked(aiApi.confirm).mockRejectedValueOnce(network()).mockResolvedValueOnce(clone(confirmed))
    const { actions } = await generate()
    const dialog = await openConfirmation(actions)
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    const retry = await screen.findByRole('button', { name: 'Gửi lại xác nhận cũ' })
    expect(screen.getByLabelText('Tên công việc 1')).toBeDisabled()
    await actions.click(retry)
    await actions.click(within(await screen.findByRole('dialog', { name: 'Xác nhận tạo công việc' })).getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    expect(vi.mocked(aiApi.confirm).mock.calls[1]?.slice(0, 5)).toEqual(vi.mocked(aiApi.confirm).mock.calls[0]?.slice(0, 5))
  })
  it('discards a stale frozen confirmation when recovery reports a newer revision and requires a new human review', async () => {
    const { actions } = await generate()
    const updated = clone(available)
    updated.revision = 2
    if (updated.payload?.tasks[0]) updated.payload.tasks[0].title = 'Nội dung phiên bản mới'
    vi.mocked(aiApi.proposal).mockResolvedValueOnce(updated)
    vi.mocked(aiApi.confirm).mockRejectedValueOnce(new ApiError(409, 'conflict', 'Stale', {}, null, 'STALE_PROPOSAL')).mockResolvedValueOnce({ ...confirmed, revision: 2 })
    const oldDialog = await openConfirmation(actions)
    await actions.click(oldDialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    await waitFor(() => expect(screen.getByLabelText('Tên công việc 1')).toHaveValue('Nội dung phiên bản mới'))
    expect(screen.queryByRole('button', { name: 'Gửi lại xác nhận cũ' })).not.toBeInTheDocument()
    expect(aiApi.confirm).toHaveBeenCalledOnce()
    const newDialog = await openConfirmation(actions)
    expect(newDialog.getByText('Nội dung phiên bản mới')).toBeVisible()
    expect(aiApi.confirm).toHaveBeenCalledOnce()
    await actions.click(newDialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    const calls = vi.mocked(aiApi.confirm).mock.calls
    expect(calls[1]?.[3].proposal_revision).toBe(2)
    expect(calls[1]?.[4]).not.toBe(calls[0]?.[4])
  })
  it('rejects recovery for a different proposal ID without allowing a frozen confirmation replay', async () => {
    const { actions } = await generate()
    vi.mocked(aiApi.proposal).mockResolvedValueOnce({ ...available, proposal_id: otherProfileId })
    vi.mocked(aiApi.confirm).mockRejectedValueOnce(network())
    const dialog = await openConfirmation(actions)
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByText(/Kết quả khôi phục không đúng đề xuất/)).toBeVisible()
    expect(screen.queryByRole('button', { name: 'Gửi lại xác nhận cũ' })).not.toBeInTheDocument()
    expect(aiApi.confirm).toHaveBeenCalledOnce()
  })
  it('aborts a frozen confirmation if the proposal URL changes while its request is being prepared', async () => {
    const { actions, cache } = await generate()
    const cancellation = deferred<void>()
    vi.spyOn(cache, 'cancelQueries').mockReturnValueOnce(cancellation.promise)
    const nextProposal = deferred<AiProposal>()
    vi.mocked(aiApi.proposal).mockReturnValueOnce(nextProposal.promise)
    const dialog = await openConfirmation(actions)
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    fireEvent.click(screen.getByRole('button', { name: 'Đổi đề xuất thử nghiệm' }))
    await waitFor(() => expect(screen.getByTestId('location')).toHaveTextContent(`?proposal=${otherProfileId}`))
    await act(async () => cancellation.resolve())
    expect(aiApi.confirm).not.toHaveBeenCalled()
    expect(screen.queryByRole('dialog', { name: 'Xác nhận tạo công việc' })).not.toBeInTheDocument()
    expect(screen.queryByLabelText('Tên công việc 1')).not.toBeInTheDocument()
    await act(async () => nextProposal.resolve({ ...available, proposal_id: otherProfileId }))
    expect(await screen.findByLabelText('Tên công việc 1')).toBeVisible()
    const freshDialog = await openConfirmation(actions)
    await actions.click(freshDialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(aiApi.confirm).toHaveBeenCalledWith(profileId, workspaceId, otherProfileId, expect.any(Object), expect.any(String), expect.any(AbortSignal))
  })
  it('does not offer a replay if reconciliation itself fails', async () => {
    const { actions } = await generate()
    vi.mocked(aiApi.confirm).mockRejectedValueOnce(network())
    vi.mocked(aiApi.proposal).mockRejectedValueOnce(network())
    const dialog = await openConfirmation(actions)
    await actions.click(dialog.getByRole('button', { name: 'Xác nhận tạo công việc' }))
    expect(await screen.findByRole('button', { name: 'Kiểm tra trạng thái' })).toBeVisible()
    await waitFor(() => expect(screen.getByRole('button', { name: 'Kiểm tra trạng thái' })).toBeEnabled())
    expect(screen.queryByRole('button', { name: 'Gửi lại xác nhận cũ' })).not.toBeInTheDocument()
    expect(aiApi.confirm).toHaveBeenCalledOnce()
  })
  it('restores an already-confirmed proposal by scoped URL with no generation', async () => {
    vi.mocked(aiApi.proposal).mockResolvedValue(clone(confirmed))
    renderRoute(`${route}?proposal=${proposalId}`)
    expect(await screen.findByRole('heading', { name: 'Đã tạo công việc' })).toBeVisible()
    expect(screen.getByRole('link', { name: 'Mở công việc 1' })).toHaveAttribute('href', `${base}/${taskId}`)
    expect(aiApi.generate).not.toHaveBeenCalled()
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })
  it('shows expiry and cannot confirm an expired proposal', async () => {
    vi.mocked(aiApi.proposal).mockResolvedValue({ ...available, status: 'EXPIRED', payload: null, expires_at: new Date(Date.now() - 1).toISOString() })
    renderRoute(`${route}?proposal=${proposalId}`)
    expect(await screen.findByRole('heading', { name: 'Đề xuất đã hết hạn' })).toBeVisible()
    expect(screen.queryByRole('button', { name: 'Kiểm tra và xác nhận' })).not.toBeInTheDocument()
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })
  it('renders sanitized throttling and disabled errors without request loops', async () => {
    vi.mocked(aiApi.generate).mockRejectedValueOnce(new ApiError(429, 'throttled', 'Wait', {}, 30))
    const { actions } = await open()
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    expect(await screen.findByRole('alert')).toHaveTextContent('Đã đạt giới hạn đề xuất')
    expect(aiApi.generate).toHaveBeenCalledOnce()
    vi.mocked(aiApi.generate).mockRejectedValueOnce(new ApiError(503, 'server', 'Disabled', {}, null, 'AI_DISABLED'))
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    expect(await screen.findByText('Bản mô phỏng chưa khả dụng')).toBeVisible()
    expect(screen.queryByLabelText('Mô tả yêu cầu giả lập')).not.toBeInTheDocument()
  })
  it('guards cancel/navigation against losing an unconfirmed local draft', async () => {
    const { actions } = await generate()
    await actions.click(screen.getByRole('link', { name: 'Hủy đề xuất' }))
    const dialog = within(await screen.findByRole('dialog', { name: 'Rời bản nháp đề xuất' }))
    await actions.click(dialog.getByRole('button', { name: 'Ở lại chỉnh sửa' }))
    expect(screen.getByLabelText('Tên công việc 1')).toHaveValue('Công việc mẫu')
    const event = new Event('beforeunload', { cancelable: true })
    window.dispatchEvent(event)
    expect(event.defaultPrevented).toBe(true)
    await actions.click(screen.getByRole('link', { name: 'Hủy đề xuất' }))
    await actions.click(within(await screen.findByRole('dialog', { name: 'Rời bản nháp đề xuất' })).getByRole('button', { name: 'Rời trang' }))
    await waitFor(() => expect(screen.getByTestId('location')).toHaveTextContent(base))
    expect(aiApi.confirm).not.toHaveBeenCalled()
  })
  it('aborts pending generation on Profile switch and does not populate the next scope', async () => {
    const waiting = deferred<AiProposal>()
    vi.mocked(aiApi.generate).mockReturnValueOnce(waiting.promise)
    const { actions, cache } = await open()
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    const signal = vi.mocked(aiApi.generate).mock.calls[0]?.[4]
    await actions.click(screen.getByRole('button', { name: 'Đổi phạm vi thử nghiệm' }))
    expect(signal?.aborted).toBe(true)
    await act(async () => waiting.resolve(clone(available)))
    expect(cache.getQueryData(aiKeys.proposal(userId, otherProfileId, workspaceId, proposalId))).toBeUndefined()
    expect(screen.queryByLabelText('Tên công việc 1')).not.toBeInTheDocument()
  })
  it('aborts a pending request on logout without repopulating private cache', async () => {
    const waiting = deferred<AiProposal>()
    vi.mocked(aiApi.generate).mockReturnValueOnce(waiting.promise)
    const { actions, cache } = await open()
    await actions.click(screen.getByRole('button', { name: 'Đề xuất công việc' }))
    const signal = vi.mocked(aiApi.generate).mock.calls[0]?.[4]
    await actions.click(screen.getByRole('button', { name: 'Đăng xuất' }))
    expect(await screen.findByRole('button', { name: 'Đăng nhập' })).toBeVisible()
    expect(signal?.aborted).toBe(true)
    await act(async () => waiting.resolve(clone(available)))
    expect(cache.getQueryData(aiKeys.proposal(userId, profileId, workspaceId, proposalId))).toBeUndefined()
  })
  it('clears a draft on quiet User change without leaving the same route', async () => {
    let forbidden: (() => void | Promise<void>) | null = null
    vi.spyOn(apiClient, 'setForbiddenHandler').mockImplementation((handler) => { forbidden = handler })
    const { cache } = await generate()
    vi.mocked(authApi.me).mockResolvedValue({ ...user, id: otherProfileId })
    await act(async () => { await forbidden?.() })
    expect(cache.getQueryData(aiKeys.proposal(userId, profileId, workspaceId, proposalId))).toBeUndefined()
    // A request in the new identity gets its own scope; old local draft is not reused.
    expect(aiApi.proposal).toHaveBeenCalledWith(profileId, workspaceId, proposalId, expect.any(AbortSignal))
  })
})
