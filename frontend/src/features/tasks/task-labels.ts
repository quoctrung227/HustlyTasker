import type { TaskPriority, TaskStatus } from '../../services/api/work-management'

export const taskStatusLabels: Record<TaskStatus, string> = {
  PENDING: 'Chờ giao việc',
  ASSIGNED: 'Đã giao việc',
  WORKING: 'Đang thực hiện',
  REVIEW: 'Đang đánh giá',
  COMPLETED: 'Hoàn thành',
  CANCELLED: 'Đã hủy (cũ)',
}

export const taskPriorityLabels: Record<TaskPriority, string> = {
  LOW: 'Thấp', MEDIUM: 'Trung bình', HIGH: 'Cao', URGENT: 'Khẩn cấp',
}
