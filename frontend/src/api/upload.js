import request from './request'

export function uploadProductImageApi(file) {
  const formData = new FormData()
  formData.append('file', file)

  return request.post('/upload/product-image', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}