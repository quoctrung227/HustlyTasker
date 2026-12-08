import { useQuery } from '@tanstack/react-query'
import { Link, useLocation, useParams, useSearchParams } from 'react-router'
import { ArrowRightIcon, ArrowUpRightIcon, BuildingsIcon, CalendarDotsIcon, ArrowLeftIcon } from '@phosphor-icons/react'
import { Alert, Badge, Card, EmptyState, ErrorState, PageSkeleton, Pagination } from '../components/ui'
import { PageHeader, dateLabel, periodLabel } from '../components/page'
import { queryKeys, tenantApi } from '../services/api/queries'
import type { Profile, Workspace } from '../services/api/types'
import { WorkspaceCreate } from '../features/workspaces/WorkspaceCreate'
import { WorkspaceActions } from '../features/workspaces/WorkspaceActions'
import { WorkspaceMembers } from '../features/workspaces/WorkspaceMembers'
import { useWorkContext } from '../features/workspaces/useWorkContext'
import { workApi } from '../services/api/work-management'
import { ProfileOnboarding } from '../features/profiles/ProfileOnboarding'
import { useAuth } from '../features/auth/AuthProvider'
import { TrashDeleteAction } from '../features/trash/TrashActions'

function usePage() {
  const [search, setSearch] = useSearchParams()
  const value = Number(search.get('page') || '1')
  const page = Number.isSafeInteger(value) && value > 0 ? value : 1
  return { page, setPage: (next: number) => setSearch(next === 1 ? {} : { page: String(next) }) }
}

function ProfileCard({ profile }: { profile: Profile }) {
  return <Link to={`/profiles/${profile.id}`} className="profile-card"><div className="profile-card__top"><span className="organization-icon"><BuildingsIcon aria-hidden="true" /></span><Badge status={profile.status} /></div><h2>{profile.name}</h2><p>Tạo ngày {dateLabel(profile.created_at)}</p><span className="profile-card__bottom">Khám phá không gian<ArrowUpRightIcon aria-hidden="true" /></span></Link>
}

export function ProfilesPage() {
  const { page, setPage } = usePage()
  const query = useQuery({ queryKey: queryKeys.profiles(page), queryFn: ({ signal }) => tenantApi.profiles(page, signal) })
  return <><PageHeader eyebrow="NHÓM CỦA BẠN" title="Tổ chức" description="Những người cùng mục tiêu. Những không gian cùng làm việc." action={query.isSuccess && query.data.count > 0 ? <Link className="button button--primary" to="/profiles/new">Tạo tổ chức</Link> : undefined} />
    <p><Link className="text-link" to="/invitations">Lời mời tổ chức của tôi</Link></p>
    <div className="list-toolbar profiles-toolbar"><p>{query.data ? <><strong>{query.data.count}</strong> tổ chức bạn có thể truy cập</> : 'Danh sách tổ chức'}</p><span className="subtle-label"><ShieldLabel />Chỉ dữ liệu được cấp quyền</span></div>
    {query.isPending ? <PageSkeleton label="Đang tải tổ chức…" /> : query.isError ? <ErrorState error={query.error} onRetry={() => void query.refetch()} /> : query.data.count === 0 ? <ProfileOnboarding /> : query.data.results.length === 0 ? <EmptyState title="Trang này không có tổ chức" description="Quay lại trang trước để xem các tổ chức bạn có quyền truy cập." action={<Link className="button button--secondary" to="/profiles">Về trang đầu</Link>} /> : <><div className="profile-grid">{query.data.results.map((profile) => <ProfileCard key={profile.id} profile={profile} />)}</div><Pagination page={page} count={query.data.count} onPageChange={setPage} /></>}
  </>
}

function ShieldLabel() { return <span className="status-dot" aria-hidden="true" /> }

function WorkspaceRows({ workspaces }: { workspaces: Workspace[] }) {
  return <ul className="workspace-list" aria-label="Không gian làm việc">{workspaces.map((workspace) => <li key={workspace.id}><Link className="workspace-row" to={`/profiles/${workspace.profile_id}/workspaces/${workspace.id}`}><span className="workspace-row__icon"><CalendarDotsIcon aria-hidden="true" /></span><div className="workspace-row__main"><span className="workspace-row__period">{periodLabel(workspace.period)}</span><h3>{workspace.name}</h3>{workspace.description && <p>{workspace.description}</p>}</div><Badge status={workspace.status} /><ArrowUpRightIcon className="workspace-row__arrow" aria-hidden="true" /></Link></li>)}</ul>
}

export function ProfileDetailPage() {
  const { profileId = '' } = useParams()
  const profile = useQuery({ queryKey: queryKeys.profile(profileId), queryFn: ({ signal }) => tenantApi.profile(profileId, signal) })
  const workspaces = useQuery({ queryKey: queryKeys.workspaces(profileId), queryFn: ({ signal }) => tenantApi.workspaces(profileId, 1, signal), enabled: profile.isSuccess })
  if (profile.isPending) return <PageSkeleton label="Đang tải thông tin tổ chức…" />
  if (profile.isError) return <><PageHeader compact title="Nội dung không khả dụng" back={{ to: '/profiles', label: 'Tổ chức' }} /><ErrorState error={profile.error} onRetry={() => void profile.refetch()} /></>
  return <><PageHeader compact eyebrow="THÔNG TIN TỔ CHỨC" title={profile.data.name} titleAccessory={<Badge status={profile.data.status} />} back={{ to: '/profiles', label: 'Tổ chức' }} action={<div className="work-page-actions organization-header-actions"><Link className="button button--secondary" to={`/profiles/${profileId}/members`}>Thành viên tổ chức</Link><Link className="button button--ghost" to="/invitations">Lời mời tổ chức của tôi</Link>
      {profile.data.can_delete === true && <TrashDeleteAction objectType="PROFILE" objectId={profile.data.id} title={profile.data.name} canDelete />}</div>} />
    <Card className="metadata-card organization-facts"><span className="organization-icon"><BuildingsIcon aria-hidden="true" /></span><dl><div><dt>Ngày tạo</dt><dd>{dateLabel(profile.data.created_at)}</dd></div><div><dt>Cập nhật lần cuối</dt><dd>{dateLabel(profile.data.updated_at)}</dd></div><div><dt>Không gian truy cập được</dt><dd>{workspaces.data?.count ?? '—'}</dd></div></dl></Card>
    <section className="section-block work-panel workspace-directory" aria-labelledby="profile-workspaces-heading"><div className="section-heading"><h2 id="profile-workspaces-heading">Không gian làm việc</h2><Link className="text-link" to={`/profiles/${profileId}/workspaces`}>Xem tất cả<ArrowRightIcon aria-hidden="true" /></Link></div>
      {workspaces.isPending ? <PageSkeleton label="Đang tải không gian…" /> : workspaces.isError ? <ErrorState error={workspaces.error} onRetry={() => void workspaces.refetch()} /> : workspaces.data.results.length === 0 ? <EmptyState title="Chưa có không gian làm việc" description="Các không gian bạn được cấp quyền trong tổ chức sẽ hiển thị tại đây." /> : <WorkspaceRows workspaces={workspaces.data.results.slice(0, 3)} />}
    </section>
  </>
}

export function WorkspacesPage() {
  const { profileId = '' } = useParams()
  const { user } = useAuth()
  const location = useLocation()
  const { page, setPage } = usePage()
  const context = useWorkContext(profileId)
  const profile = context.profile
  const query = useQuery({ queryKey: queryKeys.workspaces(profileId, page), queryFn: ({ signal }) => tenantApi.workspaces(profileId, page, signal), enabled: profile.isSuccess })
  return <><PageHeader compact eyebrow={profile.data?.name || 'TỔ CHỨC'} title="Không gian làm việc" back={{ to: `/profiles/${profileId}`, label: 'Thông tin tổ chức' }} action={<WorkspaceCreate profileId={profileId} currentUserId={user?.id} canCreate={context.active && context.capabilities.data?.createWorkspace} onCreate={(input, signal) => workApi.createWorkspace(profileId, input, signal)} onCreated={() => context.invalidate(true)} onDenied={context.denied} />} />
    {profile.isSuccess && location.state?.profileCreated === profileId && <Alert kind="success">Tổ chức đã được tạo. Tạo không gian làm việc đầu tiên để bắt đầu.</Alert>}
    {profile.isError ? <ErrorState error={profile.error} onRetry={() => void profile.refetch()} /> : profile.isPending || query.isPending ? <PageSkeleton label="Đang tải không gian…" /> : query.isError ? <ErrorState error={query.error} onRetry={() => void query.refetch()} /> : <section className="work-panel workspace-directory" aria-label="Danh sách không gian làm việc"><div className="list-toolbar"><p><strong>{query.data.count}</strong> không gian truy cập được</p><span className="subtle-label">Bao gồm không gian đã lưu trữ</span></div>{query.data.results.length === 0 ? <EmptyState title="Chưa có không gian làm việc" description={context.capabilities.data?.createWorkspace && context.active ? 'Chọn Tạo không gian để bắt đầu quản lý công việc của nhóm theo tháng.' : 'Chưa có không gian nào trong phạm vi truy cập của bạn. Liên hệ người quản trị nếu bạn cần tham gia.'} /> : <WorkspaceRows workspaces={query.data.results} />}<Pagination page={page} count={query.data.count} onPageChange={setPage} /></section>}
    </>
}

export function WorkspaceDetailPage() {
  const { profileId = '', workspaceId = '' } = useParams()
  const { user } = useAuth()
  const context = useWorkContext(profileId, workspaceId)
  const query = context.workspace
  if (query.isError || context.profile.isError) return <><PageHeader compact title="Nội dung không khả dụng" back={{ to: `/profiles/${profileId}/workspaces`, label: 'Không gian làm việc' }} /><ErrorState error={query.error || context.profile.error} onRetry={() => { void query.refetch(); void context.profile.refetch() }} /></>
  if (!query.data) return <PageSkeleton label="Đang tải không gian…" />
  const workspace = query.data
  return <>
    <div className="workspace-heading">
      <PageHeader compact eyebrow={periodLabel(workspace.period)} title={workspace.name} back={{ to: `/profiles/${profileId}/workspaces`, label: 'Không gian làm việc' }} action={<Badge status={workspace.status} />} />
      <div className="workspace-heading-actions">
        <WorkspaceActions profileId={profileId} workspace={workspace} capabilities={{ canEdit: context.active && context.capabilities.data?.manageWorkspace, canArchive: context.profile.data?.status === 'ACTIVE' && context.capabilities.data?.manageLifecycle, canRestore: context.profile.data?.status === 'ACTIVE' && context.capabilities.data?.manageLifecycle }} onUpdate={(input, signal) => workApi.updateWorkspace(profileId, workspaceId, input, signal)} onLifecycle={(action, signal) => workApi.setWorkspaceStatus(profileId, workspaceId, action, signal)} onSaved={() => context.invalidate(true)} onDenied={context.denied} />
        <a className="button button--secondary" href="#workspace-members">Thành viên / Quyền truy cập</a>
      </div>
    </div>
    {!context.active && <Alert>Không gian hoặc tổ chức đã lưu trữ. Công việc chỉ được xem theo quyền hiện tại.</Alert>}
    <Card className="workspace-task-link"><h2>Công việc của không gian</h2><Link className="button button--primary" to={`/profiles/${profileId}/workspaces/${workspaceId}/tasks`}>Xem công việc<ArrowRightIcon aria-hidden="true" /></Link></Card>
    <div className="workspace-detail-grid">
      <Card className="workspace-summary">
        <h2 className="work-panel-title"><CalendarDotsIcon aria-hidden="true" />Về không gian này</h2>
        {/* biome-ignore lint/a11y/noNoninteractiveTabindex: This bounded scroll region needs keyboard focus for reading long descriptions. */}
        <section className="workspace-summary-description" aria-label="Mô tả không gian làm việc" tabIndex={0}>
          <p className="preserve-text">{workspace.description || 'Không gian này chưa có mô tả.'}</p>
        </section>
        <Link className="text-link" to={`/profiles/${profileId}`}><ArrowLeftIcon aria-hidden="true" />Xem tổ chức</Link>
      </Card>
      <Card className="workspace-facts work-facts">
        <h2>Thông tin chung</h2>
        <dl>
          <div><dt>Kỳ làm việc</dt><dd>{periodLabel(workspace.period)}</dd></div>
          <div><dt>Trạng thái</dt><dd><Badge status={workspace.status} /></dd></div>
          <div><dt>Ngày tạo</dt><dd>{dateLabel(workspace.created_at)}</dd></div>
          <div><dt>Cập nhật gần nhất</dt><dd>{dateLabel(workspace.updated_at)}</dd></div>
        </dl>
      </Card>
    </div>
    <WorkspaceMembers key={`${user?.id}:${profileId}:${workspaceId}`} profileId={profileId} workspaceId={workspaceId} currentUserId={user?.id || ''} />
  </>
}
