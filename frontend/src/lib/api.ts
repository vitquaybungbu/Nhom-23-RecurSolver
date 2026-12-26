import type { RecurrenceRequest, RecurrenceResponse } from '../types/api'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'

export async function solveRecurrence(
  payload: RecurrenceRequest,
): Promise<RecurrenceResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/solve`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  })

  if (!response.ok) {
    throw new Error(`API trả về lỗi HTTP ${response.status}`)
  }

  return (await response.json()) as RecurrenceResponse
}
