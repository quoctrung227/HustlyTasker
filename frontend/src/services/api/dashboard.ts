import { apiClient, invalidResponse } from './client'

export const dashboardFilters = ['to_start', 'working', 'due_soon'] as const
export type DashboardFilter = typeof dashboardFilters[number]
const statuses = ['PENDING', 'ASSIGNED', 'WORKING', 'REVIEW'] as const
type AttentionStatus = typeof statuses[number]

export interface DashboardProfile { id: string; name: string; status: 'ACTIVE' | 'ARCHIVED' }
export interface DashboardTask {
  id: string; title: string; status: AttentionStatus; deadline: string | null
  workspace_id: string; workspace_name: string; profile_id: string; profile_name: string
}
export interface DashboardSummary {
  profiles: DashboardProfile[]
  counts: Record<DashboardFilter, number>
  attention: DashboardTask[]
}

const record = (value: unknown): value is Record<string, unknown> => value !== null && typeof value === 'object' && !Array.isArray(value)
const uuid = (value: unknown): value is string => typeof value === 'string' && /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(value)
const count = (value: unknown): value is number => typeof value === 'number' && Number.isSafeInteger(value) && value >= 0

function isProfile(value: unknown): value is DashboardProfile {
  return record(value) && uuid(value.id) && typeof value.name === 'string' && (value.status === 'ACTIVE' || value.status === 'ARCHIVED')
}

function isTask(value: unknown): value is DashboardTask {
  return record(value) && uuid(value.id) && uuid(value.workspace_id) && uuid(value.profile_id) &&
    typeof value.title === 'string' && typeof value.workspace_name === 'string' && typeof value.profile_name === 'string' &&
    statuses.some((status) => status === value.status) &&
    (value.deadline === null || (typeof value.deadline === 'string' && Number.isFinite(Date.parse(value.deadline))))
}

export const dashboardKeys = {
  summary: (userId: string, recent: string[], attention?: DashboardFilter) => ['dashboard', userId, recent, attention] as const,
}

export const dashboardApi = {
  async summary(recent: string[], attention?: DashboardFilter, signal?: AbortSignal): Promise<DashboardSummary> {
    const query = new URLSearchParams()
    for (const id of recent) query.append('recent', id)
    if (attention) query.set('attention', attention)
    const suffix = query.size ? `?${query}` : ''
    const value = await apiClient.request<unknown>(`v1/dashboard/${suffix}`, { signal, protected: true })
    if (!record(value) || !record(value.counts) || !Array.isArray(value.profiles) || value.profiles.length > 3 || !value.profiles.every(isProfile) ||
      !Array.isArray(value.attention) || value.attention.length > 3 || !value.attention.every(isTask)) throw invalidResponse()
    const { to_start, working, due_soon } = value.counts
    if (!count(to_start) || !count(working) || !count(due_soon)) throw invalidResponse()
    return { profiles: value.profiles, attention: value.attention, counts: { to_start, working, due_soon } }
  },
}
