import axios from 'axios'
import { message } from 'antd'

const apiClient = axios.create({
  baseURL: '/api/v1',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

apiClient.interceptors.request.use(
  (config) => {
    return config
  },
  (error) => {
    return Promise.reject(error)
  },
)

apiClient.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    const status = error.response?.status
    const detail = error.response?.data?.detail || error.message || '请求失败'

    switch (status) {
      case 400:
        message.error(`请求参数错误: ${detail}`)
        break
      case 404:
        message.error(`资源未找到: ${detail}`)
        break
      case 422:
        message.error(`参数验证失败: ${detail}`)
        break
      case 500:
        message.error(`服务器错误: ${detail}`)
        break
      default:
        if (error.code === 'ECONNABORTED') {
          message.error('请求超时，请稍后重试')
        } else if (!error.response) {
          message.error('网络错误，请检查后端服务是否启动')
        } else {
          message.error(`请求失败: ${detail}`)
        }
    }

    return Promise.reject(error)
  },
)

export default apiClient
