@echo off
setlocal EnableDelayedExpansion
title DragonRrr - push to GitHub
cd /d "%~dp0"
where git >nul 2>nul
if errorlevel 1 (
  echo [ERROR] git not found. Install Git for Windows: https://git-scm.com/download/win
  pause & exit /b 1
)
if not exist ".git" (
  git init
  git branch -M main
)
git add .
git -c user.name="DragonRrr" -c user.email="dragonrrr@local" commit -m "DragonRrr: portable speech-therapy game (Vosk, offline, one-click exe)" >nul 2>nul
git branch -M main
set "REMOTE=%~1"
if "%REMOTE%"=="" set /p REMOTE=GitHub repo URL (https://github.com/USER/REPO.git):
if "%REMOTE%"=="" (
  echo [!] no remote given - commit is local only.
  pause & exit /b 0
)
git remote remove origin >nul 2>nul
git remote add origin %REMOTE%
git push -u origin main
echo.
echo [OK] pushed. Now run Release.bat and attach DragonRrr-portable.zip to a GitHub Release.
pause