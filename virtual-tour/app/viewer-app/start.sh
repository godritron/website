#!/bin/sh
# Starts the virtual tour on a local web server and opens it in the browser.
cd "$(dirname "$0")" || exit 1
PORT="${1:-8080}"
URL="http://localhost:$PORT/"
if command -v python3 >/dev/null 2>&1; then
  ( sleep 1; if command -v xdg-open >/dev/null 2>&1; then xdg-open "$URL"; elif command -v open >/dev/null 2>&1; then open "$URL"; fi ) >/dev/null 2>&1 &
  echo "Virtual tour: $URL  (Ctrl+C to stop)"
  exec python3 -m http.server "$PORT"
elif command -v npx >/dev/null 2>&1; then
  exec npx --yes http-server -p "$PORT" -o
else
  echo "Python 3 or Node.js is needed to serve the tour locally (or upload this folder to any web host)."
  exit 1
fi
