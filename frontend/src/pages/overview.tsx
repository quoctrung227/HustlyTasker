import { useEffect, useRef, useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Link, useLocation, useSearchParams } from 'react-router'
import { ArrowRightIcon, BellIcon, BuildingsIcon, CalendarDotsIcon, ClockIcon, ListChecksIcon, PlayCircleIcon } from '@phosphor-icons/react'
import { Badge, Card, ErrorState, PageSkeleton } from '../components/ui'
import { PageHeader, dateTimeLabel } from '../components/page'
import { useAuth } from '../features/auth/AuthProvider'
import { notificationEventTitle, useUnreadCount } from '../features/notifications/NotificationHub'
import { ProfileOnboarding } from '../features/profiles/ProfileOnboarding'
import { readRecentProfiles } from '../features/profiles/RecentProfileVisit'
import { formatVietnameseDeadline } from '../features/tasks/task-deadline'
import { taskStatusLabels } from '../features/tasks/task-labels'
import { notificationApi, notificationKeys } from '../services/api/collaboration'
import { dashboardApi, dashboardFilters, dashboardKeys } from '../services/api/dashboard'
import type { DashboardFilter, DashboardTask } from '../services/api/dashboard'
import './overview.css'

const today = new Intl.DateTimeFormat('vi-VN', { dateStyle: 'full', timeZone: 'Asia/Ho_Chi_Minh' })
const indicators = {
  to_start: { label: 'Cần bắt đầu', icon: PlayCircleIcon },
  working: { label: 'Đang thực hiện', icon: ListChecksIcon },
  due_soon: { label: 'Sắp đến hạn', icon: ClockIcon },
}

function attentionLink(filter?: DashboardFilter) {
  return `/dashboard${filter ? `?attention=${filter}` : ''}#dashboard-attention`
}

function AttentionTask({ task }: { task: DashboardTask }) {
  const overdue = task.deadline !== null && Date.parse(task.deadline) < Date.now()
  const to = `/profiles/${task.profile_id}/workspaces/${task.workspace_id}/tasks?status=${task.status}`
  return <li><Link className="dashboard-task" to={to}>
    <span className="dashboard-row-label"><strong>{task.title}</strong><small>{task.profile_name} / {task.workspace_name}</small></span>
    <span className="dashboard-task-state">
      <span className={`task-status task-status--${task.status.toLowerCase()}`}>{taskStatusLabels[task.status]}</span>
      {task.deadline ? <time dateTime={task.deadline} className={overdue ? 'dashboard-late' : undefined}>
        {overdue && 'Quá hạn · '}{formatVietnameseDeadline(task.deadline)}
      </time> : <small>Chưa có thời hạn</small>}
    </span>
    <ArrowRightIcon className="dashboard-arrow" aria-hidden="true" />
  </Link></li>
}

function RecentActivity({ userId }: { userId: string }) {
  const feed = useQuery({
    queryKey: notificationKeys.feed(userId),
    queryFn: ({ signal }) => notificationApi.feed(undefined, 1, signal),
    refetchOnMount: 'always', refetchOnWindowFocus: true,
  })
  return <section aria-labelledby="dashboard-activity">
    <div className="dashboard-section-heading">
      <h2 id="dashboard-activity">Hoạt động gần đây</h2>
      <Link className="text-link" to="/notifications">Xem thông báo<ArrowRightIcon aria-hidden="true" /></Link>
    </div>
    {feed.isError ? <ErrorState error={feed.error} onRetry={() => void feed.refetch()} />
      : !feed.isSuccess || !feed.isFetchedAfterMount ? <p className="dashboard-state" role="status">Đang tải hoạt động…</p>
      : feed.data.results.length ? <ul className="dashboard-rows dashboard-activity">
        {feed.data.results.slice(0, 3).map((item) => <li key={item.id}>
          <span className="dashboard-icon"><BellIcon aria-hidden="true" /></span>
          <span className="dashboard-row-label"><strong>{notificationEventTitle(item.event_type)}</strong>
            <time dateTime={item.created_at}>{dateTimeLabel(item.created_at)}</time>
          </span>
          {!item.is_read && <><span className="dashboard-unread" aria-hidden="true" /><span className="sr-only">Chưa đọc</span></>}
        </li>)}
      </ul> : <p className="dashboard-state">Chưa có hoạt động gần đây.</p>}
  </section>
}

function ScopedDashboard({ userId, name }: { userId: string; name: string }) {
  const [recent] = useState(() => readRecentProfiles(userId))
  const [search] = useSearchParams()
  const location = useLocation()
  const attention = dashboardFilters.find((value) => value === search.get('attention'))
  const attentionHeading = useRef<HTMLHeadingElement>(null)
  const summary = useQuery({
    queryKey: dashboardKeys.summary(userId, recent, attention),
    queryFn: ({ signal }) => dashboardApi.summary(recent, attention, signal),
    refetchOnMount: 'always', refetchOnWindowFocus: true,
  })
  const unread = useUnreadCount(userId)
  const data = summary.isSuccess && summary.isFetchedAfterMount ? summary.data : undefined
  const now = new Date()

  useEffect(() => {
    if (location.hash === '#dashboard-attention') attentionHeading.current?.focus()
  }, [location])

  return <div className="dashboard-overview">
    <PageHeader title={`Xin chào, ${name}.`}
      action={<time className="dashboard-today" dateTime={now.toISOString()}><CalendarDotsIcon aria-hidden="true" />{today.format(now)}</time>} />
    <section className="dashboard-banner" aria-labelledby="dashboard-brand-message">
      <h2 id="dashboard-brand-message">Không gian tốt. <em>Cộng tác hiệu quả.</em></h2>
      <div className="dashboard-banner-shapes" aria-hidden="true"><span /><span /><span /></div>
    </section>

    <section aria-labelledby="dashboard-profiles">
      <div className="dashboard-section-heading">
        <h2 id="dashboard-profiles">Tổ chức của bạn</h2>
        <Link className="text-link" to="/profiles">Xem tất cả<ArrowRightIcon aria-hidden="true" /></Link>
      </div>
      {summary.isError ? <ErrorState error={summary.error} onRetry={() => void summary.refetch()} />
        : !data ? <PageSkeleton label="Đang tải tổ chức…" />
        : data.profiles.length ? <ul className="dashboard-profiles">
          {data.profiles.map((profile) => <li key={profile.id}>
            <Link className="dashboard-profile" to={`/profiles/${profile.id}`}>
              <span className="dashboard-icon"><BuildingsIcon aria-hidden="true" /></span>
              <span className="dashboard-row-label"><strong>{profile.name}</strong>
                {profile.status === 'ARCHIVED' && <Badge status={profile.status} />}
              </span>
              <ArrowRightIcon className="dashboard-arrow" aria-hidden="true" />
            </Link>
          </li>)}
        </ul> : <ProfileOnboarding />}
    </section>

    <nav className="dashboard-indicators" aria-label="Tổng quan công việc">
      {dashboardFilters.map((filter) => {
        const { label, icon: Icon } = indicators[filter]
        return <Link className="dashboard-indicator" key={filter} to={attentionLink(filter)} aria-current={attention === filter ? 'location' : undefined}>
          <span className="dashboard-icon"><Icon aria-hidden="true" /></span>
          <span className="dashboard-indicator-value"><span>{label}</span><strong>{data?.counts[filter]?.toLocaleString('vi-VN') ?? '—'}</strong>
            {filter === 'due_soon' && <small>Trong 72 giờ tới</small>}
          </span>
        </Link>
      })}
      <Link className="dashboard-indicator" to="/notifications" aria-describedby={unread.isError ? 'dashboard-unread-error' : undefined}>
        <span className="dashboard-icon"><BellIcon aria-hidden="true" /></span>
        <span className="dashboard-indicator-value"><span>Thông báo mới</span>
          <strong>{unread.isSuccess && unread.isFetchedAfterMount ? unread.data.toLocaleString('vi-VN') : '—'}</strong>
          {unread.isError && <small id="dashboard-unread-error">Chưa tải được số lượng</small>}
        </span>
      </Link>
    </nav>

    <div className="dashboard-panels">
      <Card className="dashboard-panel"><section aria-labelledby="dashboard-attention">
        <div className="dashboard-section-heading">
          <h2 id="dashboard-attention" ref={attentionHeading} tabIndex={-1}>Công việc cần chú ý</h2>
          {attention && <Link className="text-link" to={attentionLink()}>Bỏ lọc</Link>}
        </div>
        {attention && <p className="dashboard-filter-label">{indicators[attention].label}</p>}
        {summary.isError ? <p className="dashboard-state">Chưa thể tải công việc. Thử lại ở phần Tổ chức của bạn.</p>
          : !data ? <p className="dashboard-state" role="status">Đang tải công việc…</p>
          : data.attention.length ? <ul className="dashboard-rows">{data.attention.map((task) => <AttentionTask key={task.id} task={task} />)}</ul>
          : <p className="dashboard-state">{attention ? 'Không có công việc phù hợp với bộ lọc.' : 'Chưa có công việc cần chú ý.'}</p>}
      </section></Card>
      <Card className="dashboard-panel"><RecentActivity userId={userId} /></Card>
    </div>
  </div>
}

export function DashboardPage() {
  const { user } = useAuth()
  if (!user) return <PageSkeleton />
  return <ScopedDashboard key={user.id} userId={user.id} name={user.first_name || user.username || 'bạn'} />
}
