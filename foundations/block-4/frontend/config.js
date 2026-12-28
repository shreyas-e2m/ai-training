// Local fallback when opening index.html directly without Docker or Vercel build.
// Docker overwrites this at startup via 40-env.sh; Vercel generates dist/config.js via build.mjs.
window.__ENV__ = {
  API_URL: "http://localhost:8000"
};
