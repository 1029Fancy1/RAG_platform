import apiClient from './client'
import type { OrderResponse } from '../types'

export async function getOrder(orderNumber: string): Promise<OrderResponse> {
  return apiClient.get(`/orders/${orderNumber}`)
}
