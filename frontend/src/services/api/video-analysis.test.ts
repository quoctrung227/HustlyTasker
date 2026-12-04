import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { ApiClient, apiClient } from './client'
import { validateVideoAnalysis, validateVideoAvailability, videoApi } from './video-analysis'
import type { VideoAnalysis } from './video-analysis'

const profile = '00000000-0000-4000-8000-000000000001'
const workspace = '00000000-0000-4000-8000-000000000002'
const analysis = '00000000-0000-4000-8000-000000000003'
const key = '00000000-0000-4000-8000-000000000004'
const csrf = 'synthetic'.padEnd(64, 'a')
const path = `v1/profiles/${profile}/workspaces/${workspace}/ai/video-analyses/`
const settings = { enabled: true, reason: null, max_size_bytes: 52428800,
  max_duration_seconds: 120, max_frames: 3, max_frames_per_upload: 1 }
const completed: VideoAnalysis = {
  id: analysis, status: 'SUCCEEDED', created_at: '2027-01-01T00:00:00Z', expires_at: '2027-01-02T00:00:00Z',
  metadata: { duration_ms: 5000, width: 160, height: 90, container: 'mp4' },
  frames: [{ id: 'F1', timestamp_ms: 1250 }], observations: [
    { category: 'GRAPHICS', certainty: 'OBSERVED', description: 'Logo nằm góc phải.', frame_ids: ['F1'] },
  ],
  error_code: null, synthesis_error_code: null, proposal_id: null,
}
const partial: VideoAnalysis = {
  ...completed, status: 'PARTIAL', partial: { expected_frames: 3,
    failed_frame: { id: 'F2', timestamp_ms: 3000, error_code: 'INVALID_PROVIDER_RESPONSE' },
  },
}
const json = (data: unknown, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json' } })
const fetchMock = vi.fn<typeof fetch>()

beforeEach(() => {
  fetchMock.mockReset()
  vi.stubGlobal('fetch', fetchMock)
  apiClient.clearCsrf()
})
afterEach(() => vi.unstubAllGlobals())

describe('video analysis REST boundary', () => {
  it('sends the selected file only in a browser-owned multipart boundary with current CSRF and idempotency', async () => {
    const file = new File(['sample'], 'video.mp4', { type: 'video/mp4' })
    fetchMock.mockResolvedValueOnce(json({ csrf_token: csrf })).mockResolvedValueOnce(json(completed, 201))
    await expect(videoApi.analyze(profile, workspace, file, key)).resolves.toEqual(completed)
    const request = fetchMock.mock.calls[1]?.[1]
    expect(fetchMock.mock.calls.map(([url]) => url)).toEqual(['/api/auth/csrf/', `/api/${path}`])
    expect(request).toMatchObject({ method: 'POST', credentials: 'same-origin', redirect: 'error', cache: 'no-store',
      headers: { Accept: 'application/json', 'X-CSRFToken': csrf, 'Idempotency-Key': key } })
    expect(request?.headers).not.toHaveProperty('Content-Type')
    const body = request?.body
    if (!(body instanceof FormData)) throw new Error('Expected browser-owned multipart form.')
    expect(Array.from(body.keys())).toEqual(['video', 'share_consent'])
    expect(body.get('video')).toBe(file)
    expect(body.get('share_consent')).toBe('true')
  })

  it('rejects multipart requests outside the exact scoped upload and without a key', async () => {
    const client = new ApiClient()
    const body = new FormData()
    await expect(client.request('auth/logout/', { method: 'POST', body, idempotencyKey: key })).rejects.toThrow(TypeError)
    await expect(client.request(path, { method: 'POST', body })).rejects.toThrow(TypeError)
    await expect(client.request(`${path}${analysis}/propose/`, { method: 'POST', body, idempotencyKey: key })).rejects.toThrow(TypeError)
    expect(fetchMock).not.toHaveBeenCalled()
  })

  it('uses scope-specific OPTIONS and never accepts mismatched IDs in GET responses', async () => {
    fetchMock.mockResolvedValueOnce(json({ video_analysis: settings })).mockResolvedValueOnce(json(completed))
    await expect(videoApi.availability(profile, workspace)).resolves.toEqual(settings)
    await expect(videoApi.analysis(profile, workspace, key)).rejects.toMatchObject({ kind: 'invalid-response' })
    expect(fetchMock.mock.calls[0]?.[1]?.method).toBe('OPTIONS')
    expect(fetchMock.mock.calls[1]?.[1]?.method).toBe('GET')
  })

  it('keeps the current upload ceiling within the configured cap and fails closed at zero', () => {
    expect(validateVideoAvailability(settings)).toEqual(settings)
    const unavailable = { ...settings, enabled: false, reason: 'AI_NOT_CONFIGURED', max_frames_per_upload: 0 }
    expect(validateVideoAvailability(unavailable)).toEqual(unavailable)
    for (const capacity of [undefined, -1, 0, 4, '1']) {
      expect(() => validateVideoAvailability({ ...settings, max_frames_per_upload: capacity })).toThrow()
    }
  })

  it('validates frame associations and prohibits observations on failed or expired analysis', () => {
    expect(validateVideoAnalysis(completed)).toEqual(completed)
    expect(() => validateVideoAnalysis({ ...completed,
      observations: [{ ...completed.observations[0], frame_ids: ['F2'] }],
    })).toThrow()
    expect(() => validateVideoAnalysis({ ...completed,
      frames: [{ id: 'F1', timestamp_ms: 5001 }],
    })).toThrow()
    expect(() => validateVideoAnalysis({ ...completed, status: 'FAILED' })).toThrow()
    expect(() => validateVideoAnalysis({ ...completed, status: 'EXPIRED' })).toThrow()
    expect(() => validateVideoAnalysis({ ...completed, video: 'only a synthetic value' })).toThrow()
    expect(validateVideoAnalysis({ ...completed, status: 'EXPIRED', metadata: null, frames: [], observations: [] }).status).toBe('EXPIRED')
  })

  it('validates partial results with an omitted failed frame and safe metadata', async () => {
    fetchMock.mockResolvedValueOnce(json(partial))
    await expect(videoApi.analysis(profile, workspace, analysis)).resolves.toEqual(partial)
    expect(() => validateVideoAnalysis({ ...completed, status: 'PARTIAL' })).toThrow()
    expect(() => validateVideoAnalysis({ ...partial, status: 'SUCCEEDED' })).toThrow()
    expect(() => validateVideoAnalysis({ ...partial, status: 'EXPIRED', metadata: null, frames: [], observations: [] })).toThrow()
    expect(() => validateVideoAnalysis({ ...partial, partial: { ...partial.partial, expected_frames: 1 } })).toThrow()
    expect(() => validateVideoAnalysis({ ...partial, partial: {
      expected_frames: 3, failed_frame: { id: 'F1', timestamp_ms: 3000, error_code: 'INVALID_PROVIDER_RESPONSE' },
    } })).toThrow()
    expect(() => validateVideoAnalysis({ ...partial, partial: {
      expected_frames: 3, failed_frame: { id: 'F2', timestamp_ms: 3000, error_code: 'internal provider message' },
    } })).toThrow()
    expect(() => validateVideoAnalysis({ ...partial,
      observations: [{ ...completed.observations[0], frame_ids: ['F2'] }],
    })).toThrow()
  })

  it('accepts noncontiguous surviving frames and verifies ordered failure identities', () => {
    const firstFailure = { id: 'F1', timestamp_ms: 0, error_code: 'INVALID_PROVIDER_RESPONSE' }
    const lastFailure = { id: 'F3', timestamp_ms: 4800, error_code: 'RATE_LIMITED' }
    const surviving = {
      ...partial,
      frames: [{ id: 'F2', timestamp_ms: 3000 }],
      observations: [{ ...completed.observations[0], frame_ids: ['F2'] }],
      partial: { expected_frames: 3, failed_frame: firstFailure, failed_frames: [firstFailure, lastFailure] },
    }
    expect(validateVideoAnalysis(surviving)).toEqual(surviving)
    const middleFailure = { id: 'F2', timestamp_ms: 3000, error_code: 'INVALID_PROVIDER_RESPONSE' }
    const noncontiguous = { ...partial, frames: [...completed.frames, { id: 'F3', timestamp_ms: 4800 }],
      partial: { expected_frames: 3, failed_frame: middleFailure } }
    expect(validateVideoAnalysis(noncontiguous)).toEqual(noncontiguous)
    for (const failures of [
      [firstFailure], [firstFailure, lastFailure, middleFailure], [firstFailure, firstFailure], [firstFailure, middleFailure],
      [lastFailure, firstFailure], [{ ...firstFailure, error_code: 'RATE_LIMITED' }, lastFailure],
      [firstFailure, { ...lastFailure, timestamp_ms: 5001 }],
    ]) {
      expect(() => validateVideoAnalysis({ ...surviving, partial: { ...surviving.partial, failed_frames: failures } })).toThrow()
    }
    expect(() => validateVideoAnalysis({ ...surviving, observations: [{ ...completed.observations[0], frame_ids: ['F3'] }] })).toThrow()
  })

  it('keeps valid empty responses distinct from failures and validates the surviving frame references', () => {
    const empty = { id: 'F2', timestamp_ms: 3000 }
    const surviving = { ...completed, status: 'PARTIAL', no_evidence_frames: [empty], partial: { expected_frames: 2 } }
    expect(validateVideoAnalysis(surviving)).toEqual(surviving)
    expect(() => validateVideoAnalysis({ ...surviving, no_evidence_frames: [] })).toThrow()
    expect(() => validateVideoAnalysis({ ...surviving, no_evidence_frames: completed.frames })).toThrow()
    expect(() => validateVideoAnalysis({ ...surviving, partial: { expected_frames: 2, failed_frame: {
      ...empty, error_code: 'INVALID_PROVIDER_RESPONSE',
    } } })).toThrow()
    expect(() => validateVideoAnalysis({ ...surviving, observations: [{ ...completed.observations[0], frame_ids: ['F2'] }] })).toThrow()
  })

  it('accepts empty or verification-only results without allowing an attached proposal or direct observation', () => {
    const none = { ...completed, status: 'NO_EVIDENCE', frames: [], observations: [], no_evidence_frames: completed.frames,
      partial: { expected_frames: 1 } }
    const verifyOnly = { ...completed, status: 'NO_EVIDENCE', observations: [{
      category: 'VERIFY', certainty: 'UNKNOWN', description: 'Cần xác minh hiệu ứng.', frame_ids: ['F1'],
    }] }
    expect(validateVideoAnalysis(none)).toEqual(none)
    expect(validateVideoAnalysis(verifyOnly)).toEqual(verifyOnly)
    expect(() => validateVideoAnalysis({ ...none, proposal_id: key })).toThrow()
    const historicalError = { ...verifyOnly, synthesis_error_code: 'PROVIDER_TIMEOUT' }
    expect(validateVideoAnalysis(historicalError)).toEqual(historicalError)
    expect(() => validateVideoAnalysis({ ...completed, status: 'NO_EVIDENCE' })).toThrow()
    expect(() => validateVideoAnalysis({ ...none, status: 'EXPIRED', metadata: null })).toThrow()
  })

  it('allows partial findings from a valid frame and rejects warnings without the matching frame identity', () => {
    const warning = { id: 'F1', timestamp_ms: 1250, error_code: 'INVALID_OBSERVATION_DESCRIPTION' }
    const salvaged = { ...completed, status: 'PARTIAL', partial: { expected_frames: 1, frame_warnings: [warning] } }
    expect(validateVideoAnalysis(salvaged)).toEqual(salvaged)
    for (const frameWarnings of [[], [warning, warning], [{ ...warning, id: 'F2' }], [{ ...warning, timestamp_ms: 1249 }],
      [{ ...warning, error_code: 'PROVIDER_TIMEOUT' }]]) {
      expect(() => validateVideoAnalysis({ ...salvaged, partial: { ...salvaged.partial, frame_warnings: frameWarnings } })).toThrow()
    }
    expect(() => validateVideoAnalysis({ ...salvaged, partial: { expected_frames: 1 } })).toThrow()
  })
})
