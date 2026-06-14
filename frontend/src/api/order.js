import request from './request'

export function createOrderApi(data) {
  return request.post('/orders', data)
}

export function getBuyOrdersApi() {
  return request.get('/orders/buy')
}

export function getSellOrdersApi() {
  return request.get('/orders/sell')
}

export function getOrderDetailApi(orderId) {
  return request.get(`/orders/${orderId}`)
}

export function cancelOrderApi(orderId) {
  return request.put(`/orders/${orderId}/cancel`)
}

export function completeOrderApi(orderId) {
  return request.put(`/orders/${orderId}/complete`)
}