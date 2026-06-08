import apiClient from './client'
import type { BenchmarkResultResponse, PaginatedResponse } from '../types'

export async function runBenchmark(datasetName: string): Promise<BenchmarkResultResponse> {
  return apiClient.post('/benchmark/run', { dataset_name: datasetName })
}

export async function getBenchmarkResults(params?: {
  page?: number
  page_size?: number
}): Promise<PaginatedResponse<BenchmarkResultResponse>> {
  return apiClient.get('/benchmark/results', { params })
}

export async function getBenchmarkResult(
  runId: string,
): Promise<BenchmarkResultResponse> {
  return apiClient.get(`/benchmark/results/${runId}`)
}
