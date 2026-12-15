@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
 py -3.11 -m venv .venv || python -m venv .venv || goto fail
)
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto fail
ollama pull nomic-embed-text || goto fail
ollama show llama3.2:3b >nul || ollama pull llama3.2:3b || goto fail
.venv\Scripts\python.exe -m unittest || goto fail
echo Open http://127.0.0.1:8012 when Uvicorn starts.
.venv\Scripts\python.exe app.py
:fail
pause
