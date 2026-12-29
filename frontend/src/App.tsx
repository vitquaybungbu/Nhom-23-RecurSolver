import { useRef, useState } from "react";
import { ApiError, solve } from "./services/api";
import { SequenceAnalyzer } from "./SequenceAnalyzer";
import { TermCalculator } from "./TermCalculator";
import { Latex } from "./Latex";
import { ExportButtons } from "./ExportButtons";
import { LeanPanel } from "./LeanPanel";
import { PerformanceChart } from "./PerformanceChart";
import { makeProblem, solutionInfo } from "./integration";
import type { RecurrenceProblem, SolutionResult, SolveMethod } from "./types/api";
import "./App.css";

const METHODS: [SolveMethod, string][] = [
  ["AUTO", "Tự động"],
  ["CHARACTERISTIC_EQUATION", "Phương trình đặc trưng"],
  ["UNDETERMINED_COEFFICIENTS", "Hệ số bất định"],
  ["GENERATING_FUNCTION", "Hàm sinh"],
  ["MASTER_THEOREM", "Định lý thợ"],
  ["AKRA_BAZZI", "Akra–Bazzi"],
];

export function App() {
  const [recurrence, setRec] = useState("a(n) = 5*a(n-1) - 6*a(n-2)");
  const [initial, setInitial] = useState(["1", "4"]);
  const [variable, setVariable] = useState("n");
  const [start, setStart] = useState("0");
  const [computeInput, setComputeInput] = useState<{coefficients: string[]; initial: string[]; revision: number} | null>(null);
  const revision = useRef(0);
  const [method, setMethod] = useState<SolveMethod>("AUTO");
  const [mock, setMock] = useState(false);
  const [res, setRes] = useState<SolutionResult | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [solved, setSolved] = useState<RecurrenceProblem | null>(null);

  const reset = () => { revision.current++; setBusy(false); setRes(null); setErr(null); setSolved(null); setMock(false); };
  const changeInitial = (next: string[]) => { setInitial(next); reset(); };

  const info = res ? solutionInfo(res) : null;
  const sequence = recurrence.match(/^\s*([A-Za-z][A-Za-z0-9_]*)\s*\(/)?.[1] ?? "a";
  const loadSolver = (data: {recurrence: string; initial: string[]}) => {
    reset(); setRec(data.recurrence); setInitial(data.initial); setVariable("n"); setStart("0"); setMethod("AUTO");
    document.getElementById("solver")?.scrollIntoView();
  };
  const loadCompute = (data: {coefficients: string[]; initial: string[]}) => {
    setComputeInput(prev => ({...data, revision: (prev?.revision ?? 0) + 1}));
    document.getElementById("term-calculator")?.scrollIntoView();
  };

  const run = async () => {
    const current = ++revision.current;
    setErr(null); setRes(null); setSolved(null); setBusy(true);
    try {
      const problem = makeProblem(recurrence, initial, variable, start, method);
      const response = await solve(problem);
      if (current !== revision.current) return;
      setRes(response.result);
      setMock(response.mock);
      setSolved(problem);
    } catch (e) {
      if (current !== revision.current) return;
      setErr(e instanceof ApiError
        ? [e.body.message, e.body.details?.reason].filter(Boolean).join(" – ")
        : String(e));
    } finally { if (current === revision.current) setBusy(false); }
  };

  return (
    <div className="app-shell">
      <header className="topbar">
        <a className="brand" href="#home"><span className="brand-mark">R</span> RecurSolver</a>
        <nav aria-label="Điều hướng chính">
          <a href="#solver">Bộ giải</a><a href="#tools">Công cụ</a><a href="#performance">Hiệu năng</a>
        </nav>
        <a className="topbar-cta" href="#solver">Bắt đầu <span>↗</span></a>
      </header>

      <main>
        <section className="hero" id="home">
          <div className="hero-copy">
            <span className="eyebrow"><span className="status-dot" /> CÔNG CỤ TOÁN HỌC RỜI RẠC</span>
            <h1>Giải bài toán truy hồi.<br /><em>Hiểu từng bước.</em></h1>
            <p>Phân tích công thức truy hồi, tính số hạng lớn và kiểm chứng lời giải trong một không gian làm việc thống nhất.</p>
            <div className="hero-actions"><a className="primary-button" href="#solver">Thử bộ giải <span>→</span></a><a className="text-link" href="#tools">Khám phá công cụ</a></div>
            <div className="hero-meta"><span>01 / NHẬP BÀI TOÁN</span><span>02 / PHÂN TÍCH</span><span>03 / KIỂM CHỨNG</span></div>
          </div>
          <div className="hero-visual" aria-label="Minh họa công thức truy hồi">
            <div className="visual-top"><span>RECURSION / 001</span><span className="visual-live">● LIVE WORKSPACE</span></div>
            <div className="formula-card"><span className="formula-label">RECURRENCE RELATION</span><div>a(n) = 5a(n−1) − 6a(n−2)</div><span className="formula-foot">a(0) = 1&nbsp;&nbsp; / &nbsp;&nbsp;a(1) = 4</span></div>
            <div className="visual-bottom"><div><small>CHARACTERISTIC ROOTS</small><b>r₁ = 3 <i>·</i> r₂ = 2</b></div><div className="visual-arrow">↗</div></div>
            <div className="orbit orbit-one" /><div className="orbit orbit-two" />
          </div>
        </section>

        <section className="metrics" aria-label="Tổng quan tính năng">
          <div><b>01</b><span>Giải truy hồi</span><small>Phân tích và trình bày từng bước</small></div>
          <div><b>02</b><span>Phân tích dãy</span><small>Suy luận hệ thức từ dữ liệu</small></div>
          <div><b>03</b><span>Tính số hạng</span><small>Hỗ trợ chỉ số rất lớn</small></div>
          <div><b>04</b><span>Kiểm chứng</span><small>Kiểm tra số học và Lean</small></div>
        </section>

        <section className="workspace" id="solver">
          <div className="section-heading">
            <div><span className="eyebrow">01 / SOLVER WORKSPACE</span><h2>Bộ giải truy hồi</h2><p>Nhập công thức, điều kiện đầu và chọn phương pháp giải.</p></div>
            <span className="data-tag">RECURRENCE ENGINE</span>
          </div>
          <div className="panel solver-panel">
            <div className="field-block"><label htmlFor="recurrence">Công thức truy hồi</label><input id="recurrence" className="wide-input" value={recurrence} onChange={e => { setRec(e.target.value); reset(); }} /></div>
            <div className="index-fields field-block">
              <label>Biến chỉ số<input aria-label="Biến chỉ số" maxLength={1} value={variable} onChange={e => { setVariable(e.target.value); reset(); }} /></label>
              <label>Chỉ số bắt đầu<input aria-label="Chỉ số bắt đầu" inputMode="numeric" value={start} onChange={e => { setStart(e.target.value); reset(); }} /></label>
            </div>
            <div className="field-block"><label>Điều kiện đầu <small>({initial.length}/100)</small></label>
              <div className="initial-grid">{initial.map((value, i) => (
                <label className="initial-field" key={i}><span>{sequence}({/^\d+$/.test(start) ? Number(start)+i : "?"})</span><input aria-label={`Điều kiện đầu ${sequence}(${/^\d+$/.test(start) ? Number(start)+i : "?"})`} value={value} onChange={e => changeInitial(initial.map((v, j) => j === i ? e.target.value : v))} /></label>
              ))}</div>
              <div className="field-actions"><button className="subtle-button" onClick={() => changeInitial([...initial, ""])} disabled={initial.length >= 100}>＋ Thêm điều kiện</button><button className="subtle-button" onClick={() => changeInitial(initial.slice(0, -1))} disabled={initial.length === 0}>− Bớt điều kiện</button><button className="subtle-button" onClick={() => changeInitial([])} disabled={initial.length === 0}>Xóa toàn bộ điều kiện</button></div>
              <p className="field-note">Truy hồi chia để trị không cần danh sách điều kiện đầu; giả thiết cơ sở dương, Θ(1).</p>
            </div>
            <div className="field-block"><label htmlFor="method">Phương pháp giải</label><select id="method" value={method} onChange={e => { setMethod(e.target.value as SolveMethod); reset(); }}>{METHODS.map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select></div>
            <button className="primary-button solve-button" onClick={run} disabled={busy}>{busy ? "Đang giải…" : "Giải truy hồi"} <span>→</span></button>
            {err && <p role="alert" className="error-message">{err}</p>}
            {res && info && <section className="solution-result"><div className="result-heading"><div><span className="eyebrow">SOLUTION / OUTPUT</span><h3>{info.asymptotic ? "Độ phức tạp tiệm cận" : info.coefficientOnly ? "Hàm sinh và trích hệ số" : "Nghiệm tổng quát"}</h3></div><span className="data-tag">{res.method}</span></div>
              {mock && <p role="status" className="mock-warning">Đang dùng <b>bộ giải giả</b>: chỉ có dữ liệu nhập sẵn cho 2 bài mẫu.</p>}
              <div className="formula-output"><Latex tex={res.formula_latex} block /></div>
              {info.algebraicRootSum && <p className="field-note">Tổng nghiệm đại số chính xác. Lean kiểm chứng biểu diễn tổng lũy thừa Newton trên Q, chưa chứng minh tương đương với tổng nghiệm phức.</p>}
              {info.coefficientOnly && <p className="field-note">Chưa có công thức tường minh được xác nhận; kết quả là phép trích hệ số chính xác từ hàm sinh.</p>}
              {info.conditions.length > 0 && <div className="result-details"><b>Điều kiện áp dụng / giả thiết</b><ul>{info.conditions.map((c,i) => <li key={i}>{c}</li>)}</ul></div>}
              {info.start !== undefined && <p className="field-note">Công thức áp dụng từ chỉ số {info.start}. {info.exceptions.map(([i,v]) => `${sequence}(${i}) = ${v}`).join("; ")}</p>}
              <div className="result-details" role="status"><b>Kiểm tra số học: </b>{info.asymptotic ? "Không áp dụng cho kết luận Θ; kết quả dựa trên giả thiết định lý." : `${{passed:"Đạt", failed:"Không đạt", not_verified:"Chưa xác nhận", unavailable:"Không khả dụng"}[res.verification.numeric.status]} · ${res.verification.numeric.terms_checked} số hạng. Đối chiếu số học không phải chứng minh.`}</div>
              <ol className="solution-steps">{res.steps.map(s => <li key={s.index}><b>{s.title}</b>{s.latex && <Latex tex={s.latex} block />}{s.explanation && <p>{s.explanation}</p>}</li>)}</ol>
              {solved && <ExportButtons key={"x" + JSON.stringify(solved)} problem={solved} />}
              {solved && !info.asymptotic && <LeanPanel key={JSON.stringify(solved)} problem={solved} />}
              {info.asymptotic && <p className="field-note">Lean chưa hỗ trợ kiểm chứng Master/Akra–Bazzi trong phiên bản này.</p>}
            </section>}
          </div>
        </section>

        <section id="tools" className="tools-section">
          <div className="section-heading"><div><span className="eyebrow">02 / ANALYSIS TOOLS</span><h2>Công cụ phân tích</h2><p>Các tiện ích bổ trợ cho quá trình khám phá và tính toán dãy.</p></div></div>
          <div className="tool-grid"><div className="panel tool-panel"><span className="tool-number">TOOL / 01</span><SequenceAnalyzer onSolver={loadSolver} onCompute={loadCompute} /></div><div className="panel tool-panel" id="term-calculator"><span className="tool-number">TOOL / 02</span><TermCalculator key={computeInput?.revision ?? 0} preset={computeInput ?? undefined} /></div></div>
        </section>
        <PerformanceChart />
      </main>
      <footer className="footer"><a className="brand" href="#home"><span className="brand-mark">R</span> RecurSolver</a><span>Không gian giải và phân tích phương trình truy hồi.</span><a href="#home">Lên đầu trang ↑</a></footer>
    </div>
  );
}
