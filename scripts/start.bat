@echo off
setlocal enabledelayedexpansion

cd /d "%~dp0.."
set "VENV_DIR=.venv"

if not exist "%VENV_DIR%\Scripts\python.exe" (
    echo [PopPunk AU Studio Manager] Creazione ambiente virtuale Python...
    python -m venv "%VENV_DIR%"
    if errorlevel 1 (
        echo Errore: Python non trovato nel PATH. Installa Python 3.10+ e riprova.
        pause
        exit /b 1
    )
)

echo [PopPunk AU Studio Manager] Verifica dipendenze...
"%VENV_DIR%\Scripts\python.exe" -m pip install --upgrade pip -q
"%VENV_DIR%\Scripts\pip.exe" install -r requirements.txt -q

echo [PopPunk AU Studio Manager] Avvio server su http://127.0.0.1:8765 ...
start "" /B "%VENV_DIR%\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8765
timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:8765"

endlocal
