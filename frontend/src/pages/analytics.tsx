import { type ReactNode, useCallback, useEffect, useId, useRef, useState } from 'react'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { Link, useSearchParams } from 'react-router'
import { ChartBarIcon, CheckCircleIcon, ClockIcon, ListChecksIcon, PlayCircleIcon, UserMinusIcon, WarningCircleIcon } from '@phosphor-icons/react'
import { Alert, Button, Card, EmptyState, ErrorState, PageSkeleton, Pagination } from '../components/ui'
import { PageHeader } from '../components/page'
import { useAuth } from '../features/auth/AuthProvider'
import { ApprovalChart, StatusChart } from '../features/analytics/AnalyticsCharts'
import { TaskDateInput } from '../features/tasks/TaskDeadlineInput'
import { taskDateText } from '../features/tasks/task-deadline'
import { analyticsApi, analyticsAuthority, analyticsKeys, currentHcmMonth, employeeOrderings, formatAnalyticsVnd, isAnalyticsDate, monthDateRange } from '../services/api/analytics'
import type { AnalyticsEmployee, AnalyticsFilters, AnalyticsSummary, EmployeeOrdering } from '../services/api/analytics'
import { queryKeys, tenantApi } from '../services/api/queries'
import { isApiError } from '../services/api/client'
import { taskStatusLabels } from '../features/tasks/task-labels'
import './analytics.css'

const countLabel = (value: number) => value.toLocaleString('vi-VN')
const employeeName = (row: AnalyticsEmployee) => row.is_available && row.display_name ? row.display_name : 'Thành viên không còn khả dụng'
const orderingLabels: Record<EmployeeOrdering, string> = { '-active_tasks': 'Đang nhận: nhiều nhất', active_tasks: 'Đang nhận: ít nhất', '-approved_tasks': 'Nghiệm thu: nhiều nhất', approved_tasks: 'Nghiệm thu: ít nhất', '-approved_value': 'Giá trị nghiệm thu: cao nhất', approved_value: 'Giá trị nghiệm thu: thấp nhất' }

export function AnalyticsPage() {
  const { user } = useAuth()
  const [search, setSearch] = useSearchParams(), [profilePage, setProfilePage] = useState(1)
  const profiles = useQuery({ queryKey: queryKeys.profiles(profilePage), queryFn: ({ signal }) => tenantApi.profiles(profilePage, signal) })
  const profileId = search.get('profile_id') || profiles.data?.results[0]?.id || ''
  const selected = useQuery({ queryKey: queryKeys.profile(profileId), queryFn: ({ signal }) => tenantApi.profile(profileId, signal), enabled: !!profileId && profiles.isSuccess })
  const profileFilter = profiles.data && <div><label className="field">Chọn tổ chức<select className="input" value={profileId} onChange={(event) => { setSearch({ profile_id: event.target.value }) }}>
        {selected.data && !profiles.data.results.some((row) => row.id === profileId) && <option value={profileId}>{selected.data.name}</option>}{profiles.data.results.map((row) => <option key={row.id} value={row.id}>{row.name}</option>)}
      </select></label>{profiles.data.count > 20 && <Pagination label="Phân trang tổ chức" page={profilePage} count={profiles.data.count} onPageChange={setProfilePage} />}</div>
  return <>
    <PageHeader eyebrow="GÓC NHÌN CÔNG VIỆC" title="Thống kê" description="Theo dõi công việc và thù lao theo phạm vi truy cập" />
    {profiles.isPending ? <PageSkeleton /> : profiles.isError ? <ErrorState error={profiles.error} onRetry={() => void profiles.refetch()} /> : !profiles.data.count ? <EmptyState title="Chưa có tổ chức để thống kê" description="Tạo hoặc tham gia một tổ chức để bắt đầu theo dõi công việc." action={<Link className="button button--primary" to="/profiles">Xem tổ chức</Link>} /> : !selected.isSuccess ? <><Card className="analytics-profile-filter">{profileFilter}</Card>{selected.isError ? <ErrorState error={selected.error} /> : <PageSkeleton />}</> : <ScopedAnalytics profileFilter={profileFilter} key={`${user?.id}:${profileId}`} profileId={profileId} />}
  </>
}

function ScopedAnalytics({ profileId, profileFilter }: { profileId: string; profileFilter: ReactNode }) {
  const actorId = useAuth().user?.id ?? ''
  const cache = useQueryClient()
  const [search, setSearch] = useSearchParams(), [workspacePage, setWorkspacePage] = useState(1)
  const defaults = monthDateRange(currentHcmMonth())
  const from = search.get('from') ?? defaults.from, to = search.get('to') ?? defaults.to, workspaceId = search.get('workspace_id') ?? ''
  const valid = isAnalyticsDate(from) && isAnalyticsDate(to) && from <= to
  const filters: AnalyticsFilters = { from, to, ...(workspaceId ? { workspace_id: workspaceId } : {}) }
  const signature = `${workspaceId}|${from}|${to}`
  const [denial, setDenial] = useState<{ signature: string; error: unknown } | null>(null)
  const activeDenial = denial?.signature === signature ? denial : null
  const onDenied = useCallback((error: unknown) => {
    if (isApiError(error) && [403, 404].includes(error.status)) setDenial((previous) => previous?.signature === signature && previous.error === error ? previous : { signature, error })
  }, [signature])
  const workspaces = useQuery({ queryKey: queryKeys.workspaces(profileId, workspacePage), queryFn: ({ signal }) => tenantApi.workspaces(profileId, workspacePage, signal) })
  const selectedWorkspace = useQuery({ queryKey: queryKeys.workspace(profileId, workspaceId), queryFn: ({ signal }) => tenantApi.workspace(profileId, workspaceId, signal), enabled: !!workspaceId })
  const summary = useQuery({
    queryKey: analyticsKeys.summary(profileId, filters, actorId),
    queryFn: ({ signal }) => analyticsApi.summary(profileId, filters, signal),
    enabled: !!actorId && valid && !activeDenial,
    refetchOnMount: 'always',
  })
  const authority = summary.isSuccess ? analyticsAuthority(summary.data) : 'unresolved'
  const previousAuthority = useRef<string | null>(null)
  useEffect(() => { if (summary.isError) onDenied(summary.error) }, [summary.isError, summary.error, onDenied])
  useEffect(() => {
    if (!activeDenial) return
    // The observer is disabled before removal, so a denied payload cannot be
    // retained privately or trigger a remove/refetch/403 loop.
    void cache.cancelQueries({ queryKey: analyticsKeys.profile(profileId) }).then(() => cache.removeQueries({ queryKey: analyticsKeys.profile(profileId) }))
  }, [activeDenial, cache, profileId])
  useEffect(() => {
    if (!summary.isSuccess) return
    const previous = previousAuthority.current; previousAuthority.current = authority
    if (previous !== authority) {
      const stale = { predicate: (query: { queryKey: readonly unknown[] }) => query.queryKey[0] === 'work' && query.queryKey[1] === profileId.toLowerCase() && query.queryKey[2] === 'analytics' && ['employees', 'employee'].includes(String(query.queryKey[3])) && query.queryKey[4] !== authority }
      void cache.cancelQueries(stale).then(() => cache.removeQueries(stale))
    }
  }, [summary.isSuccess, authority, cache, profileId])
  const unavailableWorkspace = !!workspaceId && !selectedWorkspace.isSuccess
  return <div className="analytics-page">
    <Card className="analytics-filter-card">{profileFilter}<div className="analytics-workspace-filter"><label className="field">Chọn không gian làm việc<select className="input" value={workspaceId} disabled={!workspaces.isSuccess} onChange={(event) => { const next = new URLSearchParams(search); next.set('profile_id', profileId); if (event.target.value) next.set('workspace_id', event.target.value); else next.delete('workspace_id'); setSearch(next) }}><option value="">Tất cả không gian làm việc</option>
      {selectedWorkspace.data && !workspaces.data?.results.some((row) => row.id === workspaceId) && <option value={workspaceId}>{selectedWorkspace.data.name}</option>}{workspaces.data?.results.map((row) => <option key={row.id} value={row.id}>{row.name}</option>)}
    </select></label>{workspaces.isError && <ErrorState error={workspaces.error} onRetry={() => void workspaces.refetch()} />}{workspaces.data && workspaces.data.count > 20 && <Pagination label="Phân trang không gian làm việc" page={workspacePage} count={workspaces.data.count} onPageChange={setWorkspacePage} />}</div>
      <TimeFilters key={`${from}:${to}`} from={from} to={to} onApply={(range) => { const next = new URLSearchParams(search); next.set('profile_id', profileId); next.set('from', range.from); next.set('to', range.to); setSearch(next) }} />
    </Card>
    {!valid ? <Alert kind="error">Khoảng ngày trong đường dẫn chưa hợp lệ. Chọn lại khoảng ngày bắt đầu và kết thúc.</Alert> : selectedWorkspace.isError ? <ErrorState error={selectedWorkspace.error} /> : activeDenial ? <ErrorState error={activeDenial.error} onRetry={() => setDenial(null)} /> : summary.isError ? <ErrorState error={summary.error} onRetry={() => void summary.refetch()} /> : !summary.isSuccess || !summary.isFetchedAfterMount || unavailableWorkspace ? <PageSkeleton label="Đang tính thống kê từ dữ liệu thực…" /> : <AnalyticsContent key={`${profileId}:${workspaceId}:${from}:${to}:${authority}`} profileId={profileId} filters={filters} summary={summary.data} onDenied={onDenied} />}
  </div>
}

function TimeFilters({ from, to, onApply }: { from: string; to: string; onApply: (range: { from: string; to: string }) => void }) {
  const id = useId()
  const fullMonth = isAnalyticsDate(from) && from.endsWith('-01') && monthDateRange(from.slice(0, 7)).to === to
  const [mode, setMode] = useState<'month' | 'range'>(fullMonth ? 'month' : 'range')
  const [month, setMonth] = useState(isAnalyticsDate(from) ? from.slice(0, 7) : currentHcmMonth())
  const [start, setStart] = useState(from), [end, setEnd] = useState(to), [error, setError] = useState('')
  return <form className="analytics-time-filter" noValidate onSubmit={(event) => { event.preventDefault(); let range: { from: string; to: string }; try { range = mode === 'month' ? monthDateRange(month) : { from: start, to: end } } catch { setError('Chọn tháng và năm hợp lệ.'); return }; if (!isAnalyticsDate(range.from) || !isAnalyticsDate(range.to) || range.from > range.to) { setError('Ngày bắt đầu phải trước hoặc bằng ngày kết thúc hợp lệ.'); return }; if (Date.parse(`${range.to}T00:00:00Z`) - Date.parse(`${range.from}T00:00:00Z`) >= 366 * 86400000) { setError('Chọn khoảng thời gian tối đa 366 ngày, bao gồm cả hai đầu.'); return }; setError(''); onApply(range) }}>
    <label className="field">Chọn thời gian<select className="input" value={mode} onChange={(event) => setMode(event.target.value as 'month' | 'range')}><option value="month">Theo tháng</option><option value="range">Khoảng ngày</option></select></label>
    {mode === 'month' ? <label className="field">Tháng / năm<input className="input" type="month" value={month} onChange={(event) => setMonth(event.target.value)} /></label> : <div className="analytics-date-range">
      <TaskDateInput id={`${id}-start`} label="Từ ngày" value={start} onChange={setStart} hint="Định dạng ngày/tháng/năm." />
      <TaskDateInput id={`${id}-end`} label="Đến ngày" value={end} onChange={setEnd} hint="Định dạng ngày/tháng/năm." />
    </div>}
    <Button type="submit" variant="secondary">Áp dụng thời gian</Button><p className="field__hint">Tính cả ngày bắt đầu và kết thúc theo giờ Việt Nam (UTC+7). Tối đa 366 ngày mỗi lần.</p>{error && <Alert kind="error">{error}</Alert>}
  </form>
}

type KpiCard = { label: string; value: number; Icon: typeof ListChecksIcon; hint?: string; warning?: boolean }

function AnalyticsKpis({ cards, label }: { cards: KpiCard[]; label: string }) {
  return <section className="analytics-kpis" aria-label={label}>
    {cards.map(({ label, value, Icon, hint, warning }) => <Card className={`analytics-kpi${warning ? ' analytics-kpi--warning' : ''}`} key={label}>
      <div className="analytics-kpi-label"><Icon aria-hidden="true" /><h2>{label}</h2></div>
      <strong className="analytics-kpi-number">{countLabel(value)}</strong>
      {hint && <p>{hint}</p>}
    </Card>)}
  </section>
}

function EditorAnalytics({ filters, summary }: { filters: AnalyticsFilters; summary: AnalyticsSummary }) {
  const counts = Object.fromEntries(summary.distribution.map(({ status, count }) => [status, count]))
  const { total_tasks: total, overdue_tasks: overdue } = summary.kpis
  const cards = [
    { label: 'Tổng công việc', value: total, Icon: ListChecksIcon },
    { label: 'Chưa bắt đầu', value: counts.ASSIGNED ?? 0, Icon: PlayCircleIcon },
    { label: 'Đang thực hiện', value: counts.WORKING ?? 0, Icon: ChartBarIcon },
    { label: 'Chờ duyệt', value: counts.REVIEW ?? 0, Icon: ClockIcon },
    { label: 'Đã hoàn thành', value: counts.COMPLETED ?? 0, Icon: CheckCircleIcon },
    { label: 'Quá hạn', value: overdue, Icon: WarningCircleIcon, warning: true, hint: 'Có thể trùng với nhóm công việc khác.' },
  ]
  return <>
    <Alert title="Thống kê của tôi">Công việc bạn đang được giao ở các không gian làm việc có quyền Editor.</Alert>
    <div className="analytics-scope-note"><p>Số lượng công việc theo ngày tạo từ {taskDateText(filters.from)} đến {taskDateText(filters.to)}.</p></div>
    <AnalyticsKpis label="Chỉ số công việc của tôi" cards={cards} />
    {total === 0 && <EmptyState title="Chưa có công việc được giao trong khoảng thời gian này" description="Chọn khoảng ngày hoặc không gian làm việc khác để xem công việc." />}
    {summary.kpis.unverified_completed_tasks > 0 && <Alert>{countLabel(summary.kpis.unverified_completed_tasks)} công việc đã hoàn thành chưa có bằng chứng phê duyệt để đối chiếu tiền công.</Alert>}
    {summary.finance && <FinanceSection summary={summary} self />}
  </>
}

function AnalyticsContent({ profileId, filters, summary, onDenied }: { profileId: string; filters: AnalyticsFilters; summary: AnalyticsSummary; onDenied: (error: unknown) => void }) {
  if (summary.scope.mode === 'editor') return <EditorAnalytics filters={filters} summary={summary} />
  const self = summary.scope.mode === 'self'
  const cards = [
    { key: 'total_tasks', label: 'Tổng công việc', Icon: ListChecksIcon, hint: 'Công việc được tạo trong khoảng ngày đã chọn.' },
    { key: 'approved_tasks', label: 'Đã nghiệm thu', Icon: CheckCircleIcon, hint: 'Công việc tạo trong kỳ, đã hoàn thành và có đánh giá phê duyệt để đối chiếu.' },
    { key: 'working_tasks', label: 'Đang thực hiện', Icon: ChartBarIcon, hint: 'Công việc tạo trong kỳ và đang thực hiện.' },
    { key: 'review_tasks', label: 'Đang đánh giá', Icon: ClockIcon, hint: 'Công việc tạo trong kỳ và đang đánh giá.' },
    { key: 'overdue_tasks', label: 'Quá hạn', Icon: WarningCircleIcon, hint: 'Công việc tạo trong kỳ, đã quá hạn và chưa kết thúc. Có thể trùng nhóm khác.' },
    { key: 'unassigned_tasks', label: 'Chưa có người phụ trách', Icon: UserMinusIcon, hint: 'Công việc tạo trong kỳ, chưa kết thúc và hiện chưa có người phụ trách.' },
  ] as const
  return <>
    {self && <Alert title="Thống kê của tôi">Chỉ gồm công việc và thù lao bạn được phép xem của chính mình. Chọn không gian làm việc bạn quản lý để xem thống kê quản lý trong phạm vi đó.</Alert>}
    <div className="analytics-scope-note"><p><strong>Chỉ số và phân bổ:</strong> Công việc được tạo từ {taskDateText(filters.from)} đến {taskDateText(filters.to)}. Trạng thái và phân công tại thời điểm xem.</p><p><strong>Nghiệm thu theo tháng và giá trị nghiệm thu:</strong> lượt đánh giá được phê duyệt trong kỳ, kể cả công việc tạo ngoài kỳ. Một công việc có thể xuất hiện trong nhiều chỉ số.</p></div>
    <AnalyticsKpis label="Sáu chỉ số công việc" cards={cards.map(({ key, label, Icon, hint }) => ({ label, value: summary.kpis[key], Icon, hint, warning: key === 'overdue_tasks' }))} />
    {summary.kpis.unverified_completed_tasks > 0 && <Alert>{countLabel(summary.kpis.unverified_completed_tasks)} công việc đã hoàn thành nhưng chưa đối chiếu được đánh giá phê duyệt, nên chưa tính vào chỉ số nghiệm thu.</Alert>}
    {summary.kpis.unattributed_approved_tasks > 0 && <Alert>{countLabel(summary.kpis.unattributed_approved_tasks)} lượt nghiệm thu chưa đối chiếu được thành viên trong tổ chức. Tổng nghiệm thu có thể chưa được phân bổ đầy đủ vào bảng nhân viên; không suy đoán người hoàn thành.</Alert>}
    {summary.capabilities.can_view_financial_totals && summary.finance && <><FinanceSection summary={summary} self={self} /><p className="read-note">Giá trị đã nghiệm thu giữ lại lịch sử của công việc hoặc không gian đã chuyển vào Thùng rác; số lượng công việc đang hoạt động không bao gồm các mục đó.</p></>}
    <section className="analytics-charts" aria-label="Biểu đồ công việc"><StatusChart rows={summary.distribution} total={summary.kpis.total_tasks} /><ApprovalChart rows={summary.approval_trend} /></section>
    <Employees profileId={profileId} filters={filters} self={self} showFinance={summary.capabilities.can_view_financial_totals} authority={analyticsAuthority(summary)} onDenied={onDenied} />
  </>
}

function FinanceSection({ summary, self }: { summary: AnalyticsSummary; self: boolean }) {
  const finance = summary.finance
  if (!finance) return null
  const editor = summary.scope.mode === 'editor'
  const title = editor ? 'Thù lao của tôi' : self ? 'Thù lao dự kiến của tôi' : 'Thù lao dự kiến'
  return <section className="analytics-finance" aria-label={self ? title : 'Tài chính công việc'}>
    <div>
      {!editor && <p className="eyebrow">{self ? 'TRONG PHẠM VI CỦA BẠN' : 'TÀI CHÍNH CÔNG VIỆC'}</p>}
      <h2>{title}</h2>
      <p>{editor ? 'Số tiền theo công việc. Trạng thái thanh toán chưa được theo dõi.' : 'Giá trị công việc, không phải xác nhận đã thanh toán.'}</p>
    </div>
    <div className="analytics-finance-values">
      <div>
        <h3>Tổng thù lao dự kiến</h3>
        <strong>{formatAnalyticsVnd(finance.estimated_total_vnd)}</strong>
        <p>{editor ? 'Công việc tạo trong kỳ đã bắt đầu và đang thực hiện hoặc chờ duyệt.' : 'Giá trị hiện tại của công việc tạo trong kỳ.'}</p>
        <small>Số công việc chưa nhập thù lao: {countLabel(finance.estimated_unpriced_tasks)}</small>
      </div>
      <div>
        <h3>{editor ? 'Thù lao công việc hoàn thành' : 'Giá trị đã nghiệm thu'}</h3>
        <strong>{formatAnalyticsVnd(finance.approved_total_vnd)}</strong>
        <p>{editor ? 'Theo số tiền ghi nhận lúc duyệt sản phẩm của bạn trong kỳ, kể cả công việc tạo trước kỳ.' : 'Theo sự kiện nghiệm thu trong kỳ và giá trị được ghi nhận khi phê duyệt.'}</p>
        <small>Chưa nhập tại lúc nghiệm thu: {countLabel(finance.approved_unpriced_tasks)}</small>
      </div>
    </div>
    {finance.approved_unknown_tasks > 0 && <Alert>{countLabel(finance.approved_unknown_tasks)} lượt nghiệm thu cũ chưa xác định được thù lao lịch sử. Giá trị trên chưa bao gồm các lượt này; không dùng giá hiện tại để suy đoán lịch sử.</Alert>}
  </section>
}

function Employees({ profileId, filters, self, showFinance, authority, onDenied }: { profileId: string; filters: AnalyticsFilters; self: boolean; showFinance: boolean; authority: string; onDenied: (error: unknown) => void }) {
  const actorId = useAuth().user?.id ?? ''
  const [search, setSearch] = useState(''), [submittedSearch, setSubmittedSearch] = useState(''), [ordering, setOrdering] = useState<EmployeeOrdering>('-active_tasks'), [page, setPage] = useState(1), [selected, setSelected] = useState('')
  const rows = useQuery({ queryKey: analyticsKeys.employees(profileId, filters, actorId, submittedSearch, ordering, page, authority), queryFn: ({ signal }) => analyticsApi.employees(profileId, filters, submittedSearch, ordering, page, signal) })
  useEffect(() => { if (rows.isError) onDenied(rows.error) }, [rows.isError, rows.error, onDenied])
  return <section className="analytics-employees" aria-label={self ? 'Hiệu suất của tôi' : 'Hiệu suất nhân viên'}><div className="section-heading"><div><p className="eyebrow">{self ? 'CÔNG VIỆC CỦA BẠN' : 'GÓC NHÌN NHÂN VIÊN'}</p><h2>{self ? 'Hiệu suất của tôi' : 'Hiệu suất nhân viên'}</h2><p className="field__hint">Đang nhận: người đang phụ trách công việc tạo trong kỳ. Đã nghiệm thu: người đã nộp phiên bản được duyệt trong kỳ.</p></div></div>
    <Card><form className="analytics-employee-controls" onSubmit={(event) => { event.preventDefault(); setSubmittedSearch(search.trim()); setPage(1); setSelected('') }}><label className="field">Tìm nhân viên<input className="input" type="search" value={search} maxLength={100} onChange={(event) => setSearch(event.target.value)} placeholder="Họ tên hoặc tên đăng nhập" /></label><Button type="submit" variant="secondary">Tìm kiếm</Button><label className="field">Sắp xếp nhân viên<select className="input" value={ordering} onChange={(event) => { setOrdering(event.target.value as EmployeeOrdering); setPage(1); setSelected('') }}>{employeeOrderings.filter((value) => showFinance || !value.includes('value')).map((value) => <option key={value} value={value}>{orderingLabels[value]}</option>)}</select></label></form>
      {rows.isError ? <ErrorState error={rows.error} onRetry={() => void rows.refetch()} /> : !rows.isSuccess ? <PageSkeleton label="Đang tải hiệu suất nhân viên…" /> : !rows.data.results.length ? <EmptyState title="Chưa có nhân viên phù hợp" description="Thử chọn phạm vi khác hoặc xóa từ khóa tìm kiếm." /> : <><div className="analytics-table-wrap"><table className="analytics-table"><caption className="sr-only">{self ? 'Công việc trong phạm vi của tôi' : 'Hiệu suất nhân viên trong phạm vi đã chọn'}</caption><thead><tr><th scope="col">Nhân viên</th><th scope="col" aria-sort={ordering.includes('active_tasks') ? ordering.startsWith('-') ? 'descending' : 'ascending' : 'none'}>Đang nhận</th><th scope="col" aria-sort={ordering.includes('approved_tasks') ? ordering.startsWith('-') ? 'descending' : 'ascending' : 'none'}>Đã nghiệm thu</th><th scope="col">Quá hạn</th>{showFinance && <><th scope="col">Thù lao dự kiến đang nhận</th><th scope="col" aria-sort={ordering.includes('approved_value') ? ordering.startsWith('-') ? 'descending' : 'ascending' : 'none'}>Giá trị nghiệm thu</th></>}<th scope="col"><span className="sr-only">Chi tiết</span></th></tr></thead><tbody>{rows.data.results.map((row) => <tr key={row.id}><th scope="row"><span className="analytics-person"><span className="avatar" aria-hidden="true">{Array.from(employeeName(row))[0]?.toLocaleUpperCase('vi-VN')}</span><span>{employeeName(row)}</span></span></th><td data-label="Đang nhận">{countLabel(row.active_tasks)}</td><td data-label="Đã nghiệm thu">{countLabel(row.approved_tasks)}</td><td data-label="Quá hạn">{countLabel(row.overdue_tasks)}</td>{showFinance && <><td data-label="Thù lao dự kiến đang nhận" className="analytics-money">{row.finance ? <>{formatAnalyticsVnd(row.finance.active_total_vnd)}{row.finance.active_unpriced_tasks > 0 && <small>{countLabel(row.finance.active_unpriced_tasks)} công việc chưa nhập thù lao.</small>}</> : 'Không có quyền xem'}</td><td data-label="Giá trị nghiệm thu" className="analytics-money">{row.finance ? <>{formatAnalyticsVnd(row.finance.approved_total_vnd)}{row.finance.approved_unknown_tasks > 0 && <small>Chưa gồm {countLabel(row.finance.approved_unknown_tasks)} lượt chưa xác định được thù lao lịch sử.</small>}</> : 'Không có quyền xem'}</td></>}<td><Button variant="ghost" aria-label={`Xem chi tiết ${employeeName(row)}`} onClick={() => setSelected(row.id)}>Xem chi tiết</Button></td></tr>)}</tbody></table></div><Pagination page={page} count={rows.data.count} onPageChange={(next) => { setPage(next); setSelected('') }} /></>}
    </Card>{selected && !rows.isError && <EmployeePanel key={selected} profileId={profileId} membershipId={selected} filters={filters} showFinance={showFinance} authority={authority} onDenied={onDenied} onClose={() => setSelected('')} />}
  </section>
}

function EmployeePanel({ profileId, membershipId, filters, showFinance, authority, onDenied, onClose }: { profileId: string; membershipId: string; filters: AnalyticsFilters; showFinance: boolean; authority: string; onDenied: (error: unknown) => void; onClose: () => void }) {
  const actorId = useAuth().user?.id ?? ''
  const [page, setPage] = useState(1), heading = useRef<HTMLHeadingElement>(null)
  const detail = useQuery({ queryKey: analyticsKeys.employee(profileId, filters, actorId, membershipId, page, authority), queryFn: ({ signal }) => analyticsApi.employee(profileId, membershipId, filters, page, signal) })
  useEffect(() => { if (detail.isError) onDenied(detail.error) }, [detail.isError, detail.error, onDenied])
  useEffect(() => { if (detail.isSuccess) heading.current?.focus() }, [detail.isSuccess])
  if (detail.isError) return <Card><ErrorState error={detail.error} /><Button variant="secondary" onClick={onClose}>Đóng chi tiết</Button></Card>
  if (!detail.isSuccess) return <PageSkeleton label="Đang tải chi tiết nhân viên…" />
  const row = detail.data.employee
  return <Card className="analytics-employee-detail"><div className="section-heading"><h2 ref={heading} tabIndex={-1}>{employeeName(row)}</h2><Button variant="secondary" onClick={onClose}>Đóng chi tiết</Button></div><dl className="analytics-detail-stats"><div><dt>Công việc đang nhận</dt><dd>{countLabel(row.active_tasks)}</dd></div><div><dt>Công việc đã nghiệm thu</dt><dd>{countLabel(row.approved_tasks)}</dd></div><div><dt>Công việc quá hạn</dt><dd>{countLabel(row.overdue_tasks)}</dd></div>{showFinance && row.finance && <><div><dt>Giá trị đã nghiệm thu</dt><dd>{formatAnalyticsVnd(row.finance.approved_total_vnd)}</dd></div><div><dt>Giá trị công việc đang phụ trách</dt><dd>{formatAnalyticsVnd(row.finance.active_total_vnd)}</dd></div></>}</dl>{showFinance && row.finance && row.finance.approved_unknown_tasks > 0 && <Alert>Còn {countLabel(row.finance.approved_unknown_tasks)} lượt nghiệm thu chưa xác định được thù lao lịch sử.</Alert>}
    {detail.data.results.length ? <ul className="analytics-employee-tasks">{detail.data.results.map((task) => <li key={task.id}><Link className="text-link" to={`/profiles/${profileId}/workspaces/${task.workspace_id}/tasks/${task.id}`}>{task.title}</Link><span>{taskStatusLabels[task.status]}</span><small>{task.relation === 'current' ? 'Đang phụ trách' : task.relation === 'approved' ? 'Được ghi nhận nghiệm thu' : 'Đang phụ trách và đã nghiệm thu'}</small></li>)}</ul> : <p>Chưa có công việc liên quan trong phạm vi này.</p>}<Pagination page={page} count={detail.data.count} onPageChange={setPage} />
  </Card>
}
