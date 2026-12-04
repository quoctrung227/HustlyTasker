import { isAiDateTime, validateAiProposal } from './ai'
import { ApiError, apiClient, invalidResponse } from './client'

export const videoCategories = {
  OVERVIEW: 'Tổng quan và phong cách',
  GRAPHICS: 'Đồ họa và bố cục',
  TYPOGRAPHY: 'Kiểu chữ, tiêu đề và phụ đề',
  PALETTE: 'Bảng màu tham khảo',
  TRANSITIONS: 'Chuyển cảnh và hiệu ứng',
  PRODUCTION: 'Chuẩn bị và cách thực hiện',
  VERIFY: 'Điểm cần kiểm tra thêm',
} as const

export const videoCertainties = {
  OBSERVED: 'Quan sát trực tiếp',
  INFERRED: 'Suy luận từ khung hình',
  UNKNOWN: 'Chưa xác định',
} as const

export const videoObservationMaxLength = 300
export const videoRequirementsMaxLength = 1200
export const videoMaxObservations = 21

export interface VideoAvailability {
  enabled: boolean
  reason: string | null
  max_size_bytes: number
  max_duration_seconds: number
  max_frames: number
  max_frames_per_upload: number
}

export interface VideoObservation {
  category: keyof typeof videoCategories
  certainty: keyof typeof videoCertainties
  description: string
  frame_ids: string[]
}

interface VideoFrame {
  id: string
  timestamp_ms: number
}

type VideoFrameFailure = VideoFrame & { error_code: string }
type VideoFrameWarning = VideoFrame & { error_code: 'INVALID_OBSERVATION_DESCRIPTION' }

interface VideoPartialResult {
  expected_frames: number
  failed_frame?: VideoFrameFailure
  failed_frames?: VideoFrameFailure[]
  frame_warnings?: VideoFrameWarning[]
}

export interface VideoAnalysis {
  id: string
  status: 'PROCESSING' | 'SUCCEEDED' | 'PARTIAL' | 'NO_EVIDENCE' | 'FAILED' | 'EXPIRED'
  created_at: string
  expires_at: string
  metadata: { duration_ms: number; width: number; height: number; container: string } | null
  frames: VideoFrame[]
  observations: VideoObservation[]
  no_evidence_frames?: VideoFrame[]
  error_code: string | null
  proposal_id: string | null
  synthesis_error_code?: string | null
  partial?: VideoPartialResult
}

export interface VideoProposalInput {
  observations: VideoObservation[]
  approved_suggestions?: number[]
  requirements?: string
  task_count?: number
  target_deadline?: string
  accept_partial?: true
}

const record = (value: unknown): value is Record<string, unknown> => value !== null && typeof value === 'object' && !Array.isArray(value)
const uuid = (value: unknown): value is string => typeof value === 'string' && /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(value)
const integer = (value: unknown, min: number, max: number): value is number => typeof value === 'number' && Number.isSafeInteger(value) && value >= min && value <= max
const errorCode = (value: unknown) => value === null || (typeof value === 'string' && /^[A-Z][A-Z0-9_]{0,63}$/.test(value))
const exact = (value: Record<string, unknown>, fields: readonly string[]) => Object.keys(value).length === fields.length && fields.every((field) => Object.hasOwn(value, field))

function validFrame(frame: Record<string, unknown>, maxTimestamp: number): frame is Record<string, unknown> & VideoFrame {
  return typeof frame.id === 'string' && /^[a-z][a-z0-9_-]{0,23}$/i.test(frame.id) && integer(frame.timestamp_ms, 0, maxTimestamp)
}

function validFailedFrame(frame: unknown, maxTimestamp: number): frame is VideoFrameFailure {
  return record(frame) && exact(frame, ['id', 'timestamp_ms', 'error_code']) && validFrame(frame, maxTimestamp) &&
    typeof frame.error_code === 'string' && errorCode(frame.error_code)
}

export function validVideoText(value: unknown, maximum: number, required = false): value is string {
  return typeof value === 'string' && Array.from(value).length <= maximum &&
    !/[\0\uD800-\uDFFF]/u.test(value) && (!required || !!value.trim())
}

export function isObservedVideoFinding(item: VideoObservation): boolean {
  return item.category !== 'VERIFY' && item.category !== 'PRODUCTION' && item.certainty === 'OBSERVED'
}

export function validateVideoAvailability(value: unknown): VideoAvailability {
  if (!record(value) || !exact(value, ['enabled', 'reason', 'max_size_bytes', 'max_duration_seconds', 'max_frames', 'max_frames_per_upload']) ||
      typeof value.enabled !== 'boolean' || !errorCode(value.reason) || (value.enabled && value.reason !== null) ||
      !integer(value.max_size_bytes, 1, 50 * 1024 * 1024) || !integer(value.max_duration_seconds, 1, 120) ||
      !integer(value.max_frames, 1, 3) || !integer(value.max_frames_per_upload, value.enabled ? 1 : 0, value.max_frames)) throw invalidResponse()
  return value as unknown as VideoAvailability
}

function validObservation(value: unknown, frameIds: ReadonlySet<string>): value is VideoObservation {
  return record(value) && exact(value, ['category', 'certainty', 'description', 'frame_ids']) &&
    typeof value.category === 'string' && Object.hasOwn(videoCategories, value.category) &&
    typeof value.certainty === 'string' && Object.hasOwn(videoCertainties, value.certainty) &&
    validVideoText(value.description, videoObservationMaxLength, true) &&
    Array.isArray(value.frame_ids) && value.frame_ids.length >= 1 && value.frame_ids.length <= 3 &&
    value.frame_ids.every((id: unknown) => typeof id === 'string' && frameIds.has(id)) &&
    new Set(value.frame_ids).size === value.frame_ids.length
}

export function validateVideoAnalysis(value: unknown, expectedId?: string): VideoAnalysis {
  const fields = ['id', 'status', 'created_at', 'expires_at', 'metadata', 'frames', 'observations', 'error_code', 'proposal_id']
  if (!record(value)) throw invalidResponse()
  const noEvidence = value.status === 'NO_EVIDENCE'
  const incomplete = value.status === 'PARTIAL'
  const hasPartial = Object.hasOwn(value, 'partial')
  const hasEmptyFrames = Object.hasOwn(value, 'no_evidence_frames')
  if (Object.hasOwn(value, 'synthesis_error_code')) fields.push('synthesis_error_code')
  if (incomplete || (noEvidence && hasPartial)) fields.push('partial')
  if ((incomplete || noEvidence) && hasEmptyFrames) fields.push('no_evidence_frames')
  if (!exact(value, fields) ||
      !uuid(value.id) || (expectedId && value.id.toLowerCase() !== expectedId.toLowerCase()) ||
      typeof value.status !== 'string' || !['PROCESSING', 'SUCCEEDED', 'PARTIAL', 'NO_EVIDENCE', 'FAILED', 'EXPIRED'].includes(value.status) ||
      !isAiDateTime(value.created_at) || !isAiDateTime(value.expires_at) || Date.parse(value.created_at) >= Date.parse(value.expires_at) ||
      (value.proposal_id !== null && !uuid(value.proposal_id)) || !errorCode(value.error_code) ||
      (Object.hasOwn(value, 'synthesis_error_code') && !errorCode(value.synthesis_error_code)) ||
      !Array.isArray(value.frames) || value.frames.length > 3 ||
      !Array.isArray(value.observations) || value.observations.length > videoMaxObservations) throw invalidResponse()
  const metadata = value.metadata
  if (metadata !== null && (!record(metadata) || !exact(metadata, ['duration_ms', 'width', 'height', 'container']) ||
      !integer(metadata.duration_ms, 1, 120000) || !integer(metadata.width, 1, 8192) ||
      !integer(metadata.height, 1, 8192) || !validVideoText(metadata.container, 80, true))) throw invalidResponse()
  if (value.status === 'SUCCEEDED' || incomplete) {
    if (metadata === null || !value.frames.length || !value.observations.length || value.error_code !== null) throw invalidResponse()
  } else if (noEvidence) {
    if (metadata === null || value.error_code !== null || value.proposal_id !== null ||
        Boolean(value.frames.length) !== Boolean(value.observations.length) || (!value.frames.length && !hasEmptyFrames)) throw invalidResponse()
  } else if (value.observations.length || (value.status === 'EXPIRED' && (metadata !== null || value.frames.length))) {
    throw invalidResponse()
  }
  const maxTimestamp = metadata === null ? 120000 : Number(metadata.duration_ms)
  const ids = new Set<string>()
  for (const frame of value.frames) {
    if (!record(frame) || !exact(frame, ['id', 'timestamp_ms']) || !validFrame(frame, maxTimestamp) || ids.has(frame.id)) throw invalidResponse()
    ids.add(frame.id)
  }
  const seen = new Set(ids)
  if (hasEmptyFrames) {
    const frames = value.no_evidence_frames
    if (!Array.isArray(frames) || !integer(frames.length, 1, 3 - ids.size)) throw invalidResponse()
    let previousTimestamp = -1
    for (const frame of frames) {
      if (!record(frame) || !exact(frame, ['id', 'timestamp_ms']) || !validFrame(frame, maxTimestamp) ||
          seen.has(frame.id) || frame.timestamp_ms <= previousTimestamp) throw invalidResponse()
      seen.add(frame.id)
      previousTimestamp = frame.timestamp_ms
    }
  }
  if (hasPartial) {
    const partial = value.partial
    if (!record(partial)) throw invalidResponse()
    const partialFields = ['expected_frames']
    const hasFirstFailure = Object.hasOwn(partial, 'failed_frame')
    const hasFailures = Object.hasOwn(partial, 'failed_frames')
    const hasWarnings = Object.hasOwn(partial, 'frame_warnings')
    if (hasFirstFailure) partialFields.push('failed_frame')
    if (hasFailures) partialFields.push('failed_frames')
    if (hasWarnings) partialFields.push('frame_warnings')
    const first = partial.failed_frame
    if (!exact(partial, partialFields) || !integer(partial.expected_frames, value.frames.length + (hasWarnings ? 0 : 1), 3) ||
        seen.size > partial.expected_frames || (!hasEmptyFrames && !hasFirstFailure && !hasWarnings) ||
        (hasFirstFailure && (!validFailedFrame(first, maxTimestamp) || seen.has(first.id) || seen.size === partial.expected_frames))) throw invalidResponse()
    if (hasFailures) {
      const failures = partial.failed_frames
      if (!validFailedFrame(first, maxTimestamp) || !Array.isArray(failures) ||
          !integer(failures.length, 2, partial.expected_frames - seen.size)) throw invalidResponse()
      let previousTimestamp = -1
      for (const frame of failures) {
        if (!validFailedFrame(frame, maxTimestamp) || seen.has(frame.id) || frame.timestamp_ms <= previousTimestamp) throw invalidResponse()
        seen.add(frame.id)
        previousTimestamp = frame.timestamp_ms
      }
      const [leading] = failures
      if (leading.id !== first.id || leading.timestamp_ms !== first.timestamp_ms || leading.error_code !== first.error_code) throw invalidResponse()
    }
    if (hasWarnings) {
      const warnings = partial.frame_warnings
      if (!Array.isArray(warnings) || !integer(warnings.length, 1, ids.size)) throw invalidResponse()
      let previousTimestamp = -1
      for (const frame of warnings) {
        if (!validFailedFrame(frame, maxTimestamp) || frame.error_code !== 'INVALID_OBSERVATION_DESCRIPTION' ||
            frame.timestamp_ms <= previousTimestamp || !value.frames.some((candidate) =>
              candidate.id === frame.id && candidate.timestamp_ms === frame.timestamp_ms)) throw invalidResponse()
        previousTimestamp = frame.timestamp_ms
      }
    }
  }
  if (!value.observations.every((observation) => validObservation(observation, ids)) ||
      (noEvidence && value.observations.some(isObservedVideoFinding))) throw invalidResponse()
  return value as unknown as VideoAnalysis
}

function entityId(value: string) {
  if (!uuid(value)) throw new ApiError(404, 'not-found', 'Không tìm thấy nội dung hoặc bạn không có quyền truy cập.')
  return value.toLowerCase()
}

function basePath(profileId: string, workspaceId: string) {
  return `v1/profiles/${entityId(profileId)}/workspaces/${entityId(workspaceId)}/ai/video-analyses/`
}

export const videoApi = {
  async availability(profileId: string, workspaceId: string, signal?: AbortSignal) {
    const value = await apiClient.request<unknown>(basePath(profileId, workspaceId), { method: 'OPTIONS', signal, protected: true })
    if (!record(value)) throw invalidResponse()
    return validateVideoAvailability(value.video_analysis)
  },
  async analyze(profileId: string, workspaceId: string, video: File, key: string, signal?: AbortSignal) {
    const body = new FormData()
    body.set('video', video)
    body.set('share_consent', 'true')
    return validateVideoAnalysis(await apiClient.request<unknown>(basePath(profileId, workspaceId), {
      method: 'POST', body, idempotencyKey: key, signal, protected: true,
    }))
  },
  async analysis(profileId: string, workspaceId: string, id: string, signal?: AbortSignal) {
    return validateVideoAnalysis(await apiClient.request<unknown>(`${basePath(profileId, workspaceId)}${entityId(id)}/`, {
      signal, protected: true,
    }), id)
  },
  async propose(profileId: string, workspaceId: string, id: string, input: VideoProposalInput, key: string, signal?: AbortSignal) {
    const proposal = validateAiProposal(await apiClient.request<unknown>(`${basePath(profileId, workspaceId)}${entityId(id)}/propose/`, {
      method: 'POST', body: input, idempotencyKey: key, signal, protected: true,
    }))
    if (proposal.mode !== 'groq_live') throw invalidResponse()
    return proposal
  },
}
