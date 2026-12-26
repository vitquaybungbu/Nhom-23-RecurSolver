import { useState } from 'react'
import { BlockMath } from 'react-katex'
import 'katex/dist/katex.min.css'
import { solveRecurrence } from './lib/api'
import type { RecurrenceResponse } from './types/api'

export default function App() {
  const [expression, setExpression] = useState('a(n) = 2*a(n-1) + 1')
  const [result, setResult] = useState<RecurrenceResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function handleSolve() {
    setLoading(true)
    setError(null)
    setResult(null)
    try {
      setResult(await solveRecurrence({ expression, initial_conditions: {}, method: 'auto' }))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Không thể kết nối tới Backend.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="page">
      <header>
        <p className="eyebrow">DISCRETE MATHEMATICS · PROJECT 11</p>
        <h1>RecurSolver</h1>
        <p className="subtitle">Công cụ giải công thức truy hồi và diễn giải lời giải từng bước.</p>
      </header>

      <section className="panel">
        <label htmlFor="recurrence">Công thức truy hồi</label>
        <textarea id="recurrence" value={expression} onChange={(e) => setExpression(e.target.value)} />
        <button onClick={handleSolve} disabled={loading || !expression.trim()}>
          {loading ? 'Đang xử lý…' : 'Giải truy hồi'}
        </button>
        <p className="hint">Ví dụ: a(n) = 2*a(n-1) + 1. Cú pháp đầu vào sẽ được hoàn thiện cùng Parser.</p>
      </section>

      {error && <p className="error">{error}</p>}
      {result && (
        <section className="panel result">
          <h2>Kết quả</h2>
          <p>Trạng thái: {result.status}</p>
          {result.closed_form_latex && <BlockMath math={result.closed_form_latex} />}
          {result.notes?.map((note, index) => <p key={index}>{note}</p>)}
          {result.steps?.map((step, index) => (
            <article className="step" key={index}>
              <h3>{index + 1}. {step.title}</h3>
              <p>{step.explanation}</p>
              {step.latex && <BlockMath math={step.latex} />}
            </article>
          ))}
        </section>
      )}
    </main>
  )
}
