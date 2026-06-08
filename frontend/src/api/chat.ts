import apiClient from './client'
import type { ChatRequest, ChatResponse, ConversationResponse, MessageResponse, PaginatedResponse } from '../types'

export async function sendMessage(data: ChatRequest): Promise<ChatResponse> {
  return apiClient.post('/chat', data)
}

export async function getConversations(params?: {
  page?: number
  page_size?: number
}): Promise<PaginatedResponse<ConversationResponse>> {
  return apiClient.get('/conversations', { params })
}

export async function getConversation(
  conversationId: string,
): Promise<ConversationResponse> {
  return apiClient.get(`/conversations/${conversationId}`)
}

export async function getMessages(
  conversationId: string,
  params?: { page?: number; page_size?: number },
): Promise<PaginatedResponse<MessageResponse>> {
  return apiClient.get(`/conversations/${conversationId}/messages`, { params })
}
