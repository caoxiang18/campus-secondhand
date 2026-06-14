import request from './request'

export function getCategoryListApi() {
  return request.get('/categories')
}

export function createCategoryApi(data) {
  return request.post('/categories', data)
}

export function updateCategoryApi(categoryId, data) {
  return request.put(`/categories/${categoryId}`, data)
}

export function deleteCategoryApi(categoryId) {
  return request.delete(`/categories/${categoryId}`)
}