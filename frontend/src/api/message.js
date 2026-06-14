import request from './request'

export function createMessageApi(data) {
  return request.post('/messages', data)
}

export function getProductMessagesApi(productId) {
  return request.get(`/messages/product/${productId}`)
}

export function getMyMessagesApi() {
  return request.get('/messages/my')
}

export function deleteMessageApi(messageId) {
  return request.delete(`/messages/${messageId}`)
}