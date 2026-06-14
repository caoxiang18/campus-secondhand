import request from './request'

export function addFavoriteApi(data) {
  return request.post('/favorites', data)
}

export function getMyFavoritesApi() {
  return request.get('/favorites/my')
}

export function getFavoriteStatusApi(productId) {
  return request.get(`/favorites/status/${productId}`)
}

export function removeFavoriteApi(productId) {
  return request.delete(`/favorites/${productId}`)
}