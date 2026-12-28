import katex from "katex";
import "katex/dist/katex.min.css";

/** Hiển thị một công thức LaTeX. Lỗi cú pháp thì KaTeX tô đỏ, không làm sập trang. */
export function Latex({ tex, block = false }: { tex: string; block?: boolean }) {
  // KaTeX mặc định trust=false nên HTML sinh ra an toàn để chèn thẳng
  const html = katex.renderToString(tex, { displayMode: block, throwOnError: false });
  const Tag = block ? "div" : "span";
  return <Tag style={block ? { overflowX: "auto" } : undefined}
    dangerouslySetInnerHTML={{ __html: html }} />;
}
