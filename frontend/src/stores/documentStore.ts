import { create } from 'zustand'
import * as documentsApi from '../api/documents'
import type { DocumentResponse } from '../types'

interface DocumentState {
  documents: DocumentResponse[]
  loading: boolean
  uploading: boolean
  uploadProgress: number

  uploadDocument: (file: File) => Promise<DocumentResponse | null>
  loadDocuments: (page?: number, pageSize?: number) => Promise<void>
  deleteDocument: (documentId: string) => Promise<void>
  reprocessDocument: (documentId: string) => Promise<void>
  setUploadProgress: (progress: number) => void
}

export const useDocumentStore = create<DocumentState>((set, get) => ({
  documents: [],
  loading: false,
  uploading: false,
  uploadProgress: 0,

  uploadDocument: async (file: File) => {
    set({ uploading: true, uploadProgress: 0 })
    try {
      const doc = await documentsApi.uploadDocument(file, (percent) => {
        set({ uploadProgress: percent })
      })
      set((state) => ({
        documents: [doc, ...state.documents],
        uploading: false,
        uploadProgress: 0,
      }))
      return doc
    } catch {
      set({ uploading: false, uploadProgress: 0 })
      return null
    }
  },

  loadDocuments: async (page = 1, pageSize = 20) => {
    set({ loading: true })
    try {
      const response = await documentsApi.getDocuments({ page, page_size: pageSize })
      set({ documents: response.items, loading: false })
    } catch {
      set({ loading: false })
    }
  },

  deleteDocument: async (documentId: string) => {
    await documentsApi.deleteDocument(documentId)
    set((state) => ({
      documents: state.documents.filter((d) => d.id !== documentId),
    }))
  },

  reprocessDocument: async (documentId: string) => {
    const updated = await documentsApi.reprocessDocument(documentId)
    set((state) => ({
      documents: state.documents.map((d) =>
        d.id === documentId ? { ...d, status: updated.status } : d,
      ),
    }))
  },

  setUploadProgress: (progress: number) => {
    set({ uploadProgress: progress })
  },
}))
