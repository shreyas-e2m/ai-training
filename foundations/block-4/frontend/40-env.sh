#!/bin/sh
set -eu

API_URL_CLEAN=$(printf '%s' "${API_URL:-http://localhost:8000}" | sed 's:/*$::' | sed 's:\\:\\\\:g; s:":\\":g')

cat <<EOF > /usr/share/nginx/html/config.js
window.__ENV__ = {
  "API_URL": "${API_URL_CLEAN}"
};
EOF
