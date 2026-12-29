import { useMemo } from "react";
import benchmarkCsv from "./data/results_m6.csv?raw";

type Benchmark = {
  order: number;
  n: string;
  fiduccia: number;
  fiducciaMax: number;
  matrix: number;
  speedup: number;
};

function parseBenchmarks(csv: string): Benchmark[] {
  const lines = csv.trim().split(/\r?\n/);
  return lines.slice(1).map((line) => {
    const [order, n, fiduccia, fiducciaMax, matrix, speedup] = line.split(",");
    return {
      order: Number(order), n, fiduccia: Number(fiduccia),
      fiducciaMax: Number(fiducciaMax), matrix: Number(matrix),
      speedup: Number(speedup),
    };
  }).filter((row) => Number.isFinite(row.order) && row.matrix > 0);
}

const fmtSeconds = (seconds: number) =>
  seconds < 0.001 ? `${(seconds * 1000).toFixed(2)} ms` : `${seconds.toFixed(3)} s`;

export function PerformanceChart() {
  const rows = useMemo(() => parseBenchmarks(benchmarkCsv), []);
  const maxSpeedup = Math.max(...rows.map((r) => r.speedup), 1);

  return (
    <section className="panel performance" id="performance">
      <div className="section-heading">
        <div>
          <span className="eyebrow">BENCHMARK M6</span>
          <h2>Fiduccia tăng tốc khi cấp truy hồi lớn</h2>
          <p>Số liệu benchmark M6 trước đợt tối ưu bình phương đa thức; lấy từ <code>results_m6.csv</code>.</p>
        </div>
        <span className="data-tag">{rows.length} mẫu đo</span>
      </div>

      <div className="chart-grid">
        <div className="chart-card">
          <h3>Hệ số tăng tốc so với lũy thừa ma trận</h3>
          <p className="chart-subtitle">Cột cao hơn biểu thị Fiduccia nhanh hơn nhiều lần.</p>
          <div className="bar-chart" role="img" aria-label="Biểu đồ hệ số tăng tốc Fiduccia theo cấp truy hồi">
            {rows.map((row, index) => (
              <div className="bar-column" key={`${row.order}-${index}`}>
                <strong>{row.speedup.toFixed(1)}×</strong>
                <div className="bar-track">
                  <div className="bar-fill" style={{ height: `${Math.max(4, row.speedup / maxSpeedup * 100)}%` }} />
                </div>
                <span>k={row.order}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="chart-card">
          <h3>Thời gian thực thi</h3>
          <p className="chart-subtitle">So sánh Fiduccia (xanh) và ma trận (xám), đơn vị giây.</p>
          <div className="time-list">
            {rows.map((row, index) => (
              <div className="time-row" key={`${row.order}-${index}`}>
                <div className="time-label"><b>k={row.order}</b><span>{row.n.length > 12 ? "n ≈ 10¹⁸" : `n=${row.n}`}</span></div>
                <div className="time-bars">
                  <div className="time-bar fiduccia" style={{ width: `${row.fiduccia / row.matrix * 100}%` }} />
                  <div className="time-bar matrix" style={{ width: "100%" }} />
                </div>
                <div className="time-values"><span>{fmtSeconds(row.fiduccia)}</span><span>{fmtSeconds(row.matrix)}</span></div>
              </div>
            ))}
          </div>
        </div>
      </div>
      <p className="chart-note">Lưu ý: đây là số liệu benchmark đã lưu, không phải phép đo trực tiếp trên thiết bị hiện tại. “k” là cấp truy hồi.</p>
    </section>
  );
}
