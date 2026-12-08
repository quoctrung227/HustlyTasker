import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { act, render, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { MemoryRouter } from 'react-router'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { readRecentProfiles } from '../features/profiles/RecentProfileVisit'
import { apiClient } from '../services/api/client'
import { notificationApi } from '../services/api/collaboration'
import { dashboardApi, dashboardKeys } from '../services/api/dashboard'
import type { DashboardSummary } from '../services/api/dashboard'
import { DashboardPage } from './overview'

const auth = vi.hoisted(() => ({ user: { id: '00000000-0000-4000-8000-000000000501', first_name: 'An', username: 'an' } }))
vi.mock('../features/auth/AuthProvider', () => ({ useAuth: () => auth }))
const profileId = '00000000-0000-4000-8000-000000000502'
const workspaceId = '00000000-0000-4000-8000-000000000503'
const itemId = '00000000-0000-4000-8000-000000000504'
const summary: DashboardSummary = {
  profiles: [{ id: profileId, name: 'Tổ chức hiện tại', status: 'ACTIVE' }],
  counts: { to_start: 12, working: 9, due_soon: 5 },
  attention: [{ id: itemId, title: 'Cắt dựng video', workspace_id: workspaceId, workspace_name: 'Tháng 12', profile_id: profileId, profile_name: 'Tổ chức hiện tại', deadline: null, status: 'ASSIGNED' }],
}
const timestamp = '2026-12-03T05:00:00Z'
const notification = { id: itemId, profile_id: profileId, workspace_id: workspaceId, task_id: itemId, event_type: 'TASK_ASSIGNED' as const,
  title: 'Tên không dùng trực tiếp', message: 'Nội dung không dùng trực tiếp', is_read: false,
  target_url: 'https://example.test/never-follow', created_at: timestamp, updated_at: timestamp }

function setup(seed?: (cache: QueryClient) => void) {
  const cache = new QueryClient({ defaultOptions: { queries: { retry: false, gcTime: Infinity } } })
  seed?.(cache)
  render(<QueryClientProvider client={cache}><MemoryRouter initialEntries={['/dashboard']}><DashboardPage /></MemoryRouter></QueryClientProvider>)
}

beforeEach(() => {
  vi.restoreAllMocks()
  window.localStorage.clear()
  vi.spyOn(dashboardApi, 'summary').mockResolvedValue(summary)
  vi.spyOn(notificationApi, 'unreadCount').mockResolvedValue(7)
  vi.spyOn(notificationApi, 'feed').mockResolvedValue({ count: 5, next: null, previous: null, results: Array.from({ length: 5 }, (_, index) => ({ ...notification, id: `${itemId.slice(0,-1)}${index}` })) })
})

describe('Dashboard overview', () => {
  it('advances the banner while the page is visible', async () => {
    vi.useFakeTimers()
    vi.spyOn(document, 'hidden', 'get').mockReturnValue(false)
    try {
      setup()
      const banner = screen.getByRole('region', { name: 'Giới thiệu không gian làm việc' })
      await act(async () => { await vi.advanceTimersByTimeAsync(2999) })
      expect(within(banner).getByRole('button', { name: 'Xem ảnh 1' })).toHaveAttribute('aria-pressed', 'true')
      await act(async () => { await vi.advanceTimersByTimeAsync(1) })
      expect(within(banner).getByRole('button', { name: 'Xem ảnh 2' })).toHaveAttribute('aria-pressed', 'true')
      await act(async () => { await vi.advanceTimersByTimeAsync(6000) })
      expect(within(banner).getByRole('button', { name: 'Xem ảnh 1' })).toHaveAttribute('aria-pressed', 'true')
    } finally {
      vi.useRealTimers()
    }
  })

  it('pauses on focus and keeps the selected image after leaving the banner', async () => {
    vi.useFakeTimers()
    vi.spyOn(document, 'hidden', 'get').mockReturnValue(false)
    try {
      setup()
      const banner = within(screen.getByRole('region', { name: 'Giới thiệu không gian làm việc' }))
      const third = banner.getByRole('button', { name: 'Xem ảnh 3' })
      expect(banner.getAllByRole('button')).toHaveLength(3)
      act(() => third.focus())
      await act(async () => { await vi.advanceTimersByTimeAsync(3000) })
      expect(banner.getByRole('button', { name: 'Xem ảnh 1' })).toHaveAttribute('aria-pressed', 'true')
      act(() => {
        third.click()
        third.blur()
      })
      expect(third).not.toHaveFocus()
      await act(async () => { await vi.advanceTimersByTimeAsync(3000) })
      expect(banner.getByRole('heading', { name: /Hoàn thiện từng phiên bản/ })).toBeVisible()
      expect(third).toHaveAttribute('aria-pressed', 'true')
    } finally {
      vi.useRealTimers()
    }
  })

  it('renders backend totals, authorized organization and activity previews, and canonical links', async () => {
    setup()
    expect(await screen.findByRole('link', { name: 'Tổ chức hiện tại' })).toHaveAttribute('href', `/profiles/${profileId}`)
    expect(screen.getByRole('link', { name: 'Xem tất cả' })).toHaveAttribute('href', '/profiles')
    const cards = screen.getByRole('navigation', { name: 'Tổng quan công việc' })
    expect(within(cards).getByRole('link', { name: /Cần bắt đầu/ })).toHaveTextContent('12')
    expect(within(cards).getByRole('link', { name: /Thông báo mới/ })).toHaveTextContent('7')
    expect(await screen.findByRole('link', { name: /Cắt dựng video/ })).toHaveAttribute('href', `/profiles/${profileId}/workspaces/${workspaceId}/tasks?status=ASSIGNED`)
    const activity = screen.getByRole('region', { name: 'Hoạt động gần đây' })
    expect(within(activity).getAllByRole('listitem')).toHaveLength(3)
    expect(within(activity).getByRole('link', { name: 'Xem thông báo' })).toHaveAttribute('href', '/notifications')
    expect(within(activity).queryByText(notification.title)).not.toBeInTheDocument()
    await userEvent.click(within(cards).getByRole('link', { name: /Đang thực hiện/ }))
    await waitFor(() => expect(dashboardApi.summary).toHaveBeenLastCalledWith([], 'working', expect.any(AbortSignal)))
    expect(screen.getByRole('heading', { name: 'Công việc cần chú ý' })).toHaveFocus()
  })

  it('waits for a fresh result and displays request errors without zero or cached counts', async () => {
    let reject: ((error: Error) => void) | undefined
    vi.mocked(dashboardApi.summary).mockReturnValue(new Promise((_resolve, fail) => { reject = fail }))
    vi.mocked(notificationApi.unreadCount).mockRejectedValue(new Error('Test transport unavailable'))
    setup((cache) => cache.setQueryData(dashboardKeys.summary(auth.user.id, []), summary))
    expect(await screen.findByText('Đang tải tổ chức…')).toBeInTheDocument()
    expect(screen.queryByRole('link', { name: 'Tổ chức hiện tại' })).not.toBeInTheDocument()
    reject?.(new Error('Test transport unavailable'))
    expect(await screen.findByRole('alert')).toHaveTextContent('Chưa thể tải nội dung')
    expect(screen.getByRole('link', { name: /Cần bắt đầu/ })).toHaveTextContent('—')
    expect(screen.getByRole('link', { name: /Thông báo mới/ })).toHaveTextContent('Chưa tải được số lượng')
  })

  it('keeps onboarding and genuine empty values available', async () => {
    vi.mocked(dashboardApi.summary).mockResolvedValue({ profiles: [], attention: [], counts: { to_start: 0, working: 0, due_soon: 0 } })
    vi.mocked(notificationApi.feed).mockResolvedValue({ count: 0, next: null, previous: null, results: [] })
    setup()
    expect(await screen.findByRole('link', { name: 'Tạo tổ chức' })).toHaveAttribute('href', '/profiles/new')
    expect(screen.getByText('Chưa có công việc cần chú ý.')).toBeVisible()
    expect(screen.getByText('Chưa có hoạt động gần đây.')).toBeVisible()
    expect(screen.getByRole('link', { name: /Cần bắt đầu/ })).toHaveTextContent('0')
  })

  it('prioritizes local IDs for the current user without rendering stale IDs as organizations', async () => {
    window.localStorage.setItem(`hustlytasker:recent-profiles:${auth.user.id}`, JSON.stringify([itemId, 'invalid', itemId]))
    window.localStorage.setItem('hustlytasker:recent-profiles:another-user', JSON.stringify([workspaceId]))
    expect(readRecentProfiles(auth.user.id)).toEqual([itemId])
    setup()
    expect(await screen.findByRole('link', { name: 'Tổ chức hiện tại' })).toBeVisible()
    expect(dashboardApi.summary).toHaveBeenCalledWith([itemId], undefined, expect.any(AbortSignal))
    expect(within(screen.getByRole('region', { name: 'Tổ chức của bạn' })).getAllByRole('listitem')).toHaveLength(1)
  })
})

it('validates bounded Dashboard API results and keeps filters on the same origin', async () => {
  vi.mocked(dashboardApi.summary).mockRestore()
  const request = vi.spyOn(apiClient, 'request').mockResolvedValueOnce(summary)
  await expect(dashboardApi.summary([profileId], 'working')).resolves.toEqual(summary)
  expect(request).toHaveBeenCalledWith(`v1/dashboard/?recent=${profileId}&attention=working`, { signal: undefined, protected: true })
  request.mockResolvedValueOnce({ ...summary, attention: Array(4).fill(summary.attention[0]) })
  await expect(dashboardApi.summary([])).rejects.toMatchObject({ kind: 'invalid-response' })
})
