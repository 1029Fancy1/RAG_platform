import apiClient from './client'
import type { TicketRequest, TicketResponse, PaginatedResponse } from '../types'

export async function createTicket(data: TicketRequest): Promise<TicketResponse> {
  return apiClient.post('/tickets', data)
}

export async function getTickets(params?: {
  page?: number
  page_size?: number
  status?: string
  priority?: string
}): Promise<PaginatedResponse<TicketResponse>> {
  return apiClient.get('/tickets', { params })
}

export async function getTicket(
  ticketId: string,
): Promise<TicketResponse> {
  return apiClient.get(`/tickets/${ticketId}`)
}

export async function updateTicket(
  ticketId: string,
  data: Partial<TicketRequest & { status: string; assignee?: string }>,
): Promise<TicketResponse> {
  return apiClient.patch(`/tickets/${ticketId}`, data)
}
