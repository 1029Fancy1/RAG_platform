import { create } from 'zustand'
import * as chatApi from '../api/chat'
import type { ConversationResponse, MessageResponse, ChatRequest } from '../types'

interface ChatState {
  conversations: ConversationResponse[]
  currentConversationId: string | null
  messages: MessageResponse[]
  loading: boolean
  conversationsLoading: boolean

  sendMessage: (data: ChatRequest) => Promise<void>
  loadConversations: (page?: number, pageSize?: number) => Promise<void>
  loadMessages: (conversationId: string, page?: number, pageSize?: number) => Promise<void>
  setCurrentConversation: (conversationId: string | null) => void
  appendMessage: (message: MessageResponse) => void
  clearMessages: () => void
}

export const useChatStore = create<ChatState>((set, get) => ({
  conversations: [],
  currentConversationId: null,
  messages: [],
  loading: false,
  conversationsLoading: false,

  sendMessage: async (data: ChatRequest) => {
    set({ loading: true })
    try {
      const response = await chatApi.sendMessage(data)
      set((state) => ({
        currentConversationId: response.conversation_id,
        messages: [
          ...state.messages,
          {
            id: response.message_id,
            role: 'assistant',
            content: response.reply,
            sources: response.sources || [],
            created_at: new Date().toISOString(),
          },
        ],
        loading: false,
      }))

      // Refresh conversation list if this was a new conversation
      if (!data.conversation_id) {
        get().loadConversations()
      }
    } catch {
      set({ loading: false })
    }
  },

  loadConversations: async (page = 1, pageSize = 20) => {
    set({ conversationsLoading: true })
    try {
      const response = await chatApi.getConversations({ page, page_size: pageSize })
      set({ conversations: response.items, conversationsLoading: false })
    } catch {
      set({ conversationsLoading: false })
    }
  },

  loadMessages: async (conversationId: string, page = 1, pageSize = 50) => {
    set({ loading: true })
    try {
      const response = await chatApi.getMessages(conversationId, {
        page,
        page_size: pageSize,
      })
      set({
        messages: response.items.reverse(),
        currentConversationId: conversationId,
        loading: false,
      })
    } catch {
      set({ loading: false })
    }
  },

  setCurrentConversation: (conversationId: string | null) => {
    if (conversationId === null) {
      set({ currentConversationId: null, messages: [] })
    } else {
      set({ currentConversationId: conversationId })
    }
  },

  appendMessage: (message: MessageResponse) => {
    set((state) => ({ messages: [...state.messages, message] }))
  },

  clearMessages: () => {
    set({ messages: [], currentConversationId: null })
  },
}))
