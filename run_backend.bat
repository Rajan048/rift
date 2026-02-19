@echo off
echo Starting Backend...
cd /d %~dp0
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
pause
