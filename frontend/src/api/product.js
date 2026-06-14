import request from './request'

export function getProductListApi(params) {
  return request.get('/products', { params })
}

export function getProductDetailApi(productId) {
  return request.get(`/products/${productId}`)
}

export function createProductApi(data) {
  return request.post('/products', data)
}

export function getMyProductsApi() {
  return request.get('/products/my')
}

export function updateProductApi(productId, data) {
  return request.put(`/products/${productId}`, data)
}

export function offShelfProductApi(productId) {
  return request.put(`/products/${productId}/off-shelf`)
}

export function getAdminProductListApi(params) {
  return request.get('/products/admin/all', { params })
}

export function approveProductApi(productId) {
  return request.put(`/products/${productId}/approve`)
}

export function rejectProductApi(productId, data) {
  return request.put(`/products/${productId}/reject`, data)
}