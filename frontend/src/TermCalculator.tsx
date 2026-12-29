import { useState } from "react";
import { ApiError, computeTerm } from "./services/api";
import type { ComputeMethod, ComputeResult } from "./types/api";

const split = (text: string) => text.split(/[\s,;]+/).filter(Boolean);

export function TermCalculator({preset}: {preset?: {coefficients: string[]; initial: string[]}}) {
  const [coeffs, setCoeffs] = useState(preset?.coefficients.join(", ") ?? "1, 1");
  const [init, setInit] = useState(preset?.initial.join(", ") ?? "0, 1");
  const [n, setN] = useState("1000000000000000000");
  const [mod, setMod] = useState("1000000007");
  const [method, setMethod] = useState<ComputeMethod>("AUTO");
  const [res, setRes] = useState<ComputeResult | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const reset = () => { setRes(null); setErr(null); };

  const run = async () => {
    reset(); setBusy(true);
    try {
      setRes(await computeTerm({
        coefficients: split(coeffs), initial_values: split(init),
        n: n.trim(), modulus: mod.trim(), method,
      }));
    } catch (e) {
      setErr(e instanceof ApiError
        ? [e.body.message, e.body.details?.reason].filter(Boolean).join(" – ")
        : String(e));
    } finally { setBusy(false); }
  };

  const field = (label: string, value: string, set: (v: string) => void) => (
    <p><label>{label}<br />
      <input style={{ width: "100%" }} value={value} disabled={busy}
        onChange={e => { set(e.target.value); reset(); }} />
    </label></p>
  );

  return (
    <section>
      <h2>Tính số hạng lớn</h2>
      <p>a(n) = c1·a(n-1) + … + ck·a(n-k), tính theo modulo q.</p>
      {field("Hệ số c1, …, ck (số nguyên)", coeffs, setCoeffs)}
      {field("Điều kiện đầu a(0), …, a(k-1)", init, setInit)}
      {field("Chỉ số n (tối đa 10^18)", n, setN)}
      {field("Modulo q", mod, setMod)}
      <p><label>Phương pháp{" "}
        <select value={method} disabled={busy}
          onChange={e => { setMethod(e.target.value as ComputeMethod); reset(); }}>
          <option value="AUTO">Tự động</option>
          <option value="FIDUCCIA">Fiduccia</option>
          <option value="MATRIX_POWER">Lũy thừa ma trận</option>
          <option value="ITERATIVE">Vòng lặp (n ≤ 10^6)</option>
        </select>
      </label></p>
      <button onClick={run} disabled={busy}>{busy ? "Đang tính…" : "Tính"}</button>
      {err && <p role="alert" style={{ color: "crimson" }}>{err}</p>}
      {res && <div style={{ overflowWrap: "anywhere" }}>
        <h3>a({res.n}) mod {res.modulus} = {res.value}</h3>
        <p>Phương pháp: {res.method}
          {res.elapsed_ms != null && `, thời gian: ${res.elapsed_ms.toFixed(1)} ms`}</p>
      </div>}
    </section>
  );
}
