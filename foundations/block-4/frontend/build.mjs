import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const distDir = path.join(__dirname, "dist");

fs.rmSync(distDir, { recursive: true, force: true });
fs.mkdirSync(distDir, { recursive: true });

for (const file of ["index.html", "styles.css", "app.js"]) {
  fs.copyFileSync(path.join(__dirname, file), path.join(distDir, file));
}

const rawApiUrl = (process.env.API_URL || process.env.VITE_API_URL || "").trim();
const apiUrl = rawApiUrl.replace(/\/+$/, "");

const configJs = `window.__ENV__ = ${JSON.stringify({ API_URL: apiUrl }, null, 2)};\n`;
fs.writeFileSync(path.join(distDir, "config.js"), configJs, "utf8");

console.log(`Built frontend into dist/ with API_URL=${apiUrl || "(default http://localhost:8000)"}`);
