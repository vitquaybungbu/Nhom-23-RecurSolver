import { useState } from "react";
import { ApiError, solve } from "./services/api";
import type { SolutionResult } from "./types/api";

export function App() {
  const [recurrence, setRec] = useState("a(n) = 5*a(n-1) - 6*a(n-2)");
  const [a0, setA0] = useState("1");
  const [a1, setA1] = useState("4");
  const [res, setRes] = useState<SolutionResult | null>(null);
  const [err, setErr] = useState<string | null>(null);

  const run = async () => {
    setErr(null); setRes(null);
    try {
      setRes(await solve({ recurrence, initial_conditions: { "0": a0, "1": a1 },
        variable: "n", index_start: 0, method: "AUTO" }));
    } catch (e) { setErr(e instanceof ApiError ? e.body.message : String(e)); }
  };

  return (
    <main style={{ maxWidth: 720, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>RecurSolver</h1>
      <input style={{ width: "100%" }} value={recurrence} onChange={e => setRec(e.target.value)} />
      <p>a(0) = <input value={a0} onChange={e => setA0(e.target.value)} size={4} />{" "}
         a(1) = <input value={a1} onChange={e => setA1(e.target.value)} size={4} /></p>
      <button onClick={run}>Giải</button>
      {err && <p role="alert" style={{ color: "crimson" }}>{err}</p>}
      {res && <section><h2>{res.formula}</h2>
        <ol>{res.steps.map(s => <li key={s.index}><b>{s.title}</b>: <code>{s.latex}</code></li>)}</ol>
      </section>}
    </main>
  );
}
