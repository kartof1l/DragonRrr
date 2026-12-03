@echo off
setlocal EnableDelayedExpansion
title DragonRrr - portable release zip
cd /d "%~dp0"
call Build.bat
set "PYEXE="
py -3 -c "import sys" >nul 2>nul && set "PYEXE=py -3"
if not defined PYEXE set "PYEXE=python"
!PYEXE! -c "import shutil,os;p=shutil.make_archive('DragonRrr-portable','zip','dist','DragonRrr');print('[OK]',p,round(os.path.getsize(p)/1048576,1),'MB')"
echo.
echo Upload DragonRrr-portable.zip to GitHub Releases (users unzip and run the exe).
pause