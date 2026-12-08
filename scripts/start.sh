#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"

VENV_DIR="$PROJECT_DIR/.venv"
DATA_DIR="$PROJECT_DIR/data"
PID_FILE="$DATA_DIR/server.pid"
LOG_FILE="$DATA_DIR/server.log"

mkdir -p "$DATA_DIR"

if [ ! -d "$VENV_DIR" ]; then
  echo "[PopPunk AU Studio Manager] Creazione ambiente virtuale Python..."
  python3 -m venv "$VENV_DIR"
fi

echo "[PopPunk AU Studio Manager] Verifica dipendenze..."
"$VENV_DIR/bin/python" -m pip install --upgrade pip -q
"$VENV_DIR/bin/pip" install -r requirements.txt -q

if [ -f "$PID_FILE" ] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
  echo "[PopPunk AU Studio Manager] Server già attivo (PID $(cat "$PID_FILE"))."
else
  echo "[PopPunk AU Studio Manager] Avvio server in background su http://127.0.0.1:8765 ..."
  nohup "$VENV_DIR/bin/python" -m uvicorn backend.main:app --host 127.0.0.1 --port 8765 > "$LOG_FILE" 2>&1 &
  echo $! > "$PID_FILE"
  sleep 2
fi

if command -v open >/dev/null 2>&1; then
  open "http://127.0.0.1:8765"
fi

echo "Dashboard disponibile su http://127.0.0.1:8765 (Log: $LOG_FILE)"
