#!/usr/bin/env sh
set -e
cd "$(dirname "$0")/.."
if [ -x ".venv/bin/python" ]; then
  PYTHON=".venv/bin/python"
else
  PYTHON="python"
fi
PORT="${PORT:-8000}"
if command -v lsof >/dev/null 2>&1; then
  PIDS=$(lsof -ti:"$PORT" 2>/dev/null || true)
  if [ -n "$PIDS" ]; then
    echo "Stopping process on port $PORT: $PIDS"
    kill $PIDS 2>/dev/null || true
    sleep 1
  fi
fi
"$PYTHON" manage.py migrate --noinput
"$PYTHON" manage.py seed_db
exec "$PYTHON" manage.py runserver "127.0.0.1:${PORT}"