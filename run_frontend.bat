@echo off
echo Starting Frontend...
cd /d %~dp0\frontend
npm install
npm run dev
pause
