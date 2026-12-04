import { useEffect } from 'react'
import { useQuery } from '@tanstack/react-query'
import { useMatch } from 'react-router'
import { queryKeys, tenantApi } from '../../services/api/queries'

const profileIdPattern = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i
const storageKey = (userId: string) => `hustlytasker:recent-profiles:${userId}`
const recentLimit = 20

export function readRecentProfiles(userId: string): string[] {
  try {
    const value: unknown = JSON.parse(window.localStorage.getItem(storageKey(userId)) ?? '[]')
    if (!Array.isArray(value)) return []
    const ids = value.filter((id): id is string => typeof id === 'string' && profileIdPattern.test(id))
    return [...new Set(ids.map((id) => id.toLowerCase()))].slice(0, recentLimit)
  } catch { return [] }
}

function VerifiedProfileVisit({ userId, profileId }: { userId: string; profileId: string }) {
  const profile = useQuery({
    queryKey: queryKeys.profile(profileId),
    queryFn: ({ signal }) => tenantApi.profile(profileId, signal),
    refetchOnMount: 'always',
  })
  const confirmed = profile.isSuccess && profile.isFetchedAfterMount
  useEffect(() => {
    if (!confirmed) return
    const id = profileId.toLowerCase()
    const visits = readRecentProfiles(userId).filter((previous) => previous !== id)
    try {
      window.localStorage.setItem(storageKey(userId), JSON.stringify([id, ...visits].slice(0, recentLimit)))
    } catch { /* Storage access is optional. */ }
  }, [confirmed, profileId, userId])
  return null
}

export function RecentProfileVisit({ userId }: { userId: string }) {
  const match = useMatch('/profiles/:profileId/*')
  const profileId = match?.params.profileId
  return profileId && profileIdPattern.test(profileId)
    ? <VerifiedProfileVisit key={`${userId}:${profileId}`} userId={userId} profileId={profileId} />
    : null
}
