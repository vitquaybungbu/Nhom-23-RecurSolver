import { useState } from "react";
import { ApiError, inferSequence } from "./services/api";
import type { SequenceInferResult } from "./types/api";

export function SequenceAnalyzer() {
  const [text, setText] = useState("1, 1, 2, 3, 5, 8, 13, 21");
  const [res, setRes] = useState<SequenceInferResult | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const run = async () => {
    setErr(null); setRes(null);
    const terms = text.split(/[\s,;]+/).filter(Boolean);
    if (terms.length < 2) { setErr("Nhập ít nhất 2 số hạng."); return; }
    setBusy(true);
    try {
      setRes(await inferSequence({ terms }));
    } catch (e) {
      // lỗi kiểm tra dữ liệu có lý do chi tiết trong details.reason
      setErr(e instanceof ApiError
        ? [e.body.message, e.body.details?.reason].filter(Boolean).join(" – ")
        : String(e));
    } finally { setBusy(false); }
  };

  return (
    <section>
      <h2>Phân tích dãy số</h2>
      <p>Các số hạng (số nguyên hoặc p/q), cách nhau bằng dấu phẩy:</p>
      <textarea style={{ width: "100%" }} rows={3} value={text}
        onChange={e => { setText(e.target.value); setRes(null); setErr(null); }} />
      <button onClick={run} disabled={busy}>{busy ? "Đang tính…" : "Tìm truy hồi"}</button>
      {err && <p role="alert" style={{ color: "crimson" }}>{err}</p>}
      {res && <div style={{ overflowWrap: "anywhere" }}>
        <h3>{res.recurrence}</h3>
        <p>Cấp: {res.order}. Số hạng đã nhập: {res.terms_given}.</p>
        {res.order > 0 && <p>Điều kiện đầu: {Object.entries(res.initial_conditions ?? {})
          .map(([i, v]) => `a(${i}) = ${v}`).join(", ")}</p>}
        {!res.uniquely_determined &&
          <p style={{ color: "darkorange" }}>Chưa đủ số hạng để xác định duy nhất: cần ít nhất {2 * res.order}.</p>}
        <p><small>Kết quả chỉ được kiểm trên các số hạng đã nhập, không phải chứng minh cho cả dãy.</small></p>
      </div>}
    </section>
  );
}
