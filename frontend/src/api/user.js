import request from './request'

export function getMyProfileApi() {
  return request.get('/users/me')
}

export function updateMyProfileApi(data) {
  return request.put('/users/me', data)
}

export function updateMyPasswordApi(data) {
  return request.put('/users/me/password', data)
}

export function getAllUsersApi() {
  return request.get('/users/admin/all')
}

export function disableUserApi(userId) {
  return request.put(`/users/admin/${userId}/disable`)
}

export function enableUserApi(userId) {
  return request.put(`/users/admin/${userId}/enable`)
}