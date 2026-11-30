import type { WorkspaceAccessRole } from '../../services/api/workspace-access'

export const workspaceRoleLabels: Record<WorkspaceAccessRole, string> = {
  ADMIN: 'Quản trị viên không gian',
  MEMBER: 'Thành viên thực hiện',
  VIEWER: 'Chỉ xem',
}
