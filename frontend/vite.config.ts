import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// Chuyen tiep /api sang FastAPI nen khong can cau hinh CORS.
// Dung 127.0.0.1 (khong dung localhost) vi uvicorn mac dinh chi nghe IPv4.
const proxy = { "/api": "http://127.0.0.1:8000" };

export default defineConfig({
  plugins: [react()],
  server: { port: 5173, proxy },
  preview: { proxy },
});
