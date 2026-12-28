import { useState } from "react";
import { ApiError, exportSolution } from "./services/api";
import type { ExportFormat } from "./services/api";
import type { RecurrenceProblem } from "./types/api";

const FILES: Record<ExportFormat, string> = { markdown: "loi_giai.md", json: "loi_giai.json", pdf: "loi_giai.pdf" };

export function ExportButtons({ problem }: { problem: RecurrenceProblem }) {
  const [err, setErr] = useState<string | null>(null);

  const download = async (format: ExportFormat) => {
    setErr(null);
    try {
      const url = URL.createObjectURL(await exportSolution(problem, format));
      const link = document.createElement("a");
      link.href = url;
      link.download = FILES[format];
      link.click();
      // thu hồi trễ một chút để trình duyệt kịp bắt đầu tải
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    } catch (e) {
      setErr(e instanceof ApiError ? e.body.message : String(e));
    }
  };

  return (
    <div>
      <h3>Xuất lời giải</h3>
      <button onClick={() => download("markdown")}>Tải Markdown</button>{" "}
      <button onClick={() => download("json")}>Tải JSON</button>{" "}
      <button onClick={() => download("pdf")}>Tải PDF</button>
      {err && <p role="alert" style={{ color: "crimson" }}>{err}</p>}
    </div>
  );
}
