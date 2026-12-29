import { useState } from "react";
import { ApiError, verifyLean } from "./services/api";
import { isLeanVerified } from "./types/api";
import type { RecurrenceProblem, VerificationResult } from "./types/api";

const LABELS = {
  passed: "Lean chưa xác nhận đầy đủ",
  failed: "Lean từ chối chứng minh",
  not_verified: "Chưa được kiểm chứng (chứng minh còn sorry)",
  unavailable: "Chưa kiểm chứng được",
};

export function LeanPanel({ problem }: { problem: RecurrenceProblem }) {
  const [res, setRes] = useState<VerificationResult | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const run = async () => {
    setErr(null); setRes(null); setBusy(true);
    try {
      setRes(await verifyLean(problem));
    } catch (e) {
      setErr(e instanceof ApiError ? e.body.message : String(e));
    } finally { setBusy(false); }
  };

  return (
    <div>
      <h3>Kiểm chứng bằng Lean 4</h3>
      <button onClick={run} disabled={busy}>
        {busy ? "Đang chạy Lean (tối đa 60 giây)…" : "Kiểm chứng"}</button>
      {err && <p role="alert" style={{ color: "crimson" }}>{err}</p>}
      {res && (isLeanVerified(res)
        ? <p style={{ color: "green" }}>Đã được Lean 4 chứng minh (không còn sorry).{res.lean.log && <><br /><small>{res.lean.log}</small></>}</p>
        : <p style={{ color: "darkorange" }}>{LABELS[res.lean.status]}
            {res.lean.log && <><br /><small>{res.lean.log}</small></>}</p>)}
    </div>
  );
}
