@echo off
cd /d "%~dp0"
set "PYEXE="
py -3 -c "import sys" >nul 2>nul && set "PYEXE=py -3"
if not defined PYEXE set "PYEXE=python"
!PYEXE! get_model.py
pause