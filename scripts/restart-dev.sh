#!/usr/bin/env sh
set -e
cd "$(dirname "$0")/.."
PORT="${PORT:-8000}"
if command -v lsof >/dev/null 2>&1; then
  PIDS=$(lsof -ti:"$PORT" 2>/dev/null || true)
  if [ -n "$PIDS" ]; then
    echo "Stopping process on port $PORT: $PIDS"
    kill $PIDS 2>/dev/null || true
    sleep 1
  fi
fi
exec uvicorn app.main:app --reload --host 127.0.0.1 --port "$PORT"