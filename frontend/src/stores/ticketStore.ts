import { create } from 'zustand'
import * as ticketsApi from '../api/tickets'
import type { TicketRequest, TicketResponse } from '../types'

interface TicketState {
  tickets: TicketResponse[]
  loading: boolean
  currentStatusFilter: string | undefined

  createTicket: (data: TicketRequest) => Promise<TicketResponse | null>
  loadTickets: (params?: {
    page?: number
    pageSize?: number
    status?: string
    priority?: string
  }) => Promise<void>
  updateTicket: (
    ticketId: string,
    data: Partial<TicketRequest & { status: string; assignee?: string }>,
  ) => Promise<TicketResponse | null>
  setStatusFilter: (status: string | undefined) => void
}

export const useTicketStore = create<TicketState>((set, get) => ({
  tickets: [],
  loading: false,
  currentStatusFilter: undefined,

  createTicket: async (data: TicketRequest) => {
    try {
      const ticket = await ticketsApi.createTicket(data)
      set((state) => ({
        tickets: [ticket, ...state.tickets],
      }))
      return ticket
    } catch {
      return null
    }
  },

  loadTickets: async (params) => {
    set({ loading: true })
    try {
      const response = await ticketsApi.getTickets({
        page: params?.page || 1,
        page_size: params?.pageSize || 20,
        status: params?.status,
        priority: params?.priority,
      })
      set({ tickets: response.items, loading: false })
    } catch {
      set({ loading: false })
    }
  },

  updateTicket: async (ticketId, data) => {
    try {
      const updated = await ticketsApi.updateTicket(ticketId, data)
      set((state) => ({
        tickets: state.tickets.map((t) =>
          t.id === ticketId ? { ...t, ...updated } : t,
        ),
      }))
      return updated
    } catch {
      return null
    }
  },

  setStatusFilter: (status: string | undefined) => {
    set({ currentStatusFilter: status })
  },
}))
