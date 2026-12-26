export interface RecurrenceRequest {
  expression: string
  initial_conditions: Record<number, string>
  variable?: string
  method?: 'auto' | 'characteristic' | 'master' | 'generating_function'
}

export interface SolutionStep {
  title: string
  explanation: string
  latex?: string | null
}

export interface RecurrenceResponse {
  status: 'success' | 'unsupported'
  recurrence_type?: string | null
  method?: string | null
  closed_form_latex?: string | null
  steps: SolutionStep[]
  notes: string[]
}
