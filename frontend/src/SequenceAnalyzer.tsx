import { useState } from "react";
import { ApiError, inferSequence } from "./services/api";
import { sequenceTransfer } from "./integration";
import type { SequenceInferResult } from "./types/api";

export function SequenceAnalyzer({onSolver, onCompute}: {
  onSolver: (data: {recurrence: string; initial: string[]}) => void;
  onCompute: (data: {coefficients: string[]; initial: string[]}) => void;
}) {
  const [text, setText] = useState("1, 1, 2, 3, 5, 8, 13, 21");
  const [training, setTraining] = useState("");
  const [res, setRes] = useState<SequenceInferResult | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const run = async () => {
    setErr(null); setRes(null);
    const terms = text.split(/[\s,;]+/).filter(Boolean);
    if (terms.length < 2) { setErr("Nhập ít nhất 2 số hạng."); return; }
    const training_terms = training.trim() === "" ? undefined : Number(training);
    if (training_terms !== undefined && (!/^\d+$/.test(training.trim()) || !Number.isSafeInteger(training_terms) || training_terms < 1 || training_terms >= terms.length)) {
      setErr("Số hạng huấn luyện phải từ 1 đến N-1."); return;
    }
    setBusy(true);
    try {
      setRes(await inferSequence({ terms, training_terms }));
    } catch (e) {
      // lỗi kiểm tra dữ liệu có lý do chi tiết trong details.reason
      setErr(e instanceof ApiError
        ? [e.body.message, e.body.details?.reason].filter(Boolean).join(" – ")
        : String(e));
    } finally { setBusy(false); }
  };

  const transfer = res ? sequenceTransfer(res) : null;

  return (
    <section>
      <h2>Phân tích dãy số</h2>
      <p>Các số hạng (số nguyên hoặc p/q), cách nhau bằng dấu phẩy:</p>
      <textarea style={{ width: "100%" }} rows={3} value={text} disabled={busy}
        onChange={e => { setText(e.target.value); setRes(null); setErr(null); }} />
      <label>Số hạng huấn luyện (để trống: dùng toàn bộ dãy)
        <input type="number" min={1} step={1} value={training} disabled={busy}
          onChange={e => { setTraining(e.target.value); setRes(null); setErr(null); }} />
      </label>
      <button onClick={run} disabled={busy}>{busy ? "Đang tính…" : "Tìm truy hồi"}</button>
      {err && <p role="alert" style={{ color: "crimson" }}>{err}</p>}
      {res && <div style={{ overflowWrap: "anywhere" }}>
        <h3>{res.recurrence}</h3>
        <p>Cấp: {res.order}. Số hạng đã nhập: {res.terms_given}.</p>
        {res.order > 0 && <p>Điều kiện đầu: {Object.entries(res.initial_conditions ?? {})
          .map(([i, v]) => `a(${i}) = ${v}`).join(", ")}</p>}
        {!res.uniquely_determined &&
          <p style={{ color: "darkorange" }}>Chưa đủ số hạng huấn luyện để xác định duy nhất truy hồi cấp nhỏ nhất: cần ít nhất {2 * res.order}.</p>}
        {res.training_terms != null ? <p>
          Huấn luyện: {res.training_terms} số hạng. Kiểm tra giữ lại: {res.terms_held_out_checked}/{res.terms_given - res.training_terms}.
          {res.holdout_passed === false ? ` Không khớp tại a(${res.first_holdout_mismatch}).` : " Khớp dữ liệu giữ lại."}
        </p> : <p>Kiểm tra hậu nghiệm: {res.terms_held_out_checked} số hạng; không phải tập giữ lại độc lập.</p>}
        {transfer && <div className="field-actions">
          <button disabled={!transfer.solver} onClick={() => transfer.solver && onSolver(transfer.solver)}>Dùng bộ giải</button>
          <button disabled={!transfer.compute} onClick={() => transfer.compute && onCompute(transfer.compute)}>Tính số hạng lớn</button>
        </div>}
        {transfer && res.holdout_passed !== false && !transfer.compute && <p><small>Tính modulo cần hệ số và điều kiện đầu nguyên, tối đa 100 ký tự mỗi giá trị.</small></p>}
        {transfer && res.holdout_passed !== false && !transfer.solver && <p><small>Không chuyển được sang bộ giải tuyến tính hiện tại (dãy 0 hoặc ngoài giới hạn đầu vào).</small></p>}
        <p><small>Kết quả chỉ được kiểm trên các số hạng đã nhập, không phải chứng minh cho cả dãy.</small></p>
      </div>}
    </section>
  );
}
