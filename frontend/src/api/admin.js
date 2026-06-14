import request from './request'

export function getAdminDashboardApi() {
  return request.get('/admin/dashboard')
}