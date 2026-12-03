@echo off
setlocal enableextensions
cd /d "%~dp0"
where python >nul 2>nul || (
  echo Python не найден - открывается файл напрямую
  start "" "%~dp0Играть.bat"
  goto :eof
)
start "" "http://localhost:8765/index.html"
python -m http.server 8765 --bind 127.0.0.1