import apiClient from './client'
import type { DocumentResponse, PaginatedResponse } from '../types'

export async function uploadDocument(
  file: File,
  onProgress?: (percent: number) => void,
): Promise<DocumentResponse> {
  const formData = new FormData()
  formData.append('file', file)

  return apiClient.post('/documents/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
    onUploadProgress: (progressEvent) => {
      if (progressEvent.total && onProgress) {
        const percent = Math.round((progressEvent.loaded * 100) / progressEvent.total)
        onProgress(percent)
      }
    },
  })
}

export async function getDocuments(params?: {
  page?: number
  page_size?: number
}): Promise<PaginatedResponse<DocumentResponse>> {
  return apiClient.get('/documents', { params })
}

export async function getDocument(
  documentId: string,
): Promise<DocumentResponse> {
  return apiClient.get(`/documents/${documentId}`)
}

export async function deleteDocument(documentId: string): Promise<void> {
  return apiClient.delete(`/documents/${documentId}`)
}

export async function reprocessDocument(documentId: string): Promise<DocumentResponse> {
  return apiClient.post(`/documents/${documentId}/reprocess`)
}
