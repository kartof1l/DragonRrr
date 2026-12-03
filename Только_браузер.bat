@echo off
setlocal enabledelayedexpansion
title Dragon Rrr - browser only
set "DIR=%~dp0"
set "URL=file:///%DIR:\=/%index.html"
set "BR="
for %%P in (chrome.exe msedge.exe browser.exe firefox.exe) do (
  if not defined BR (
    for /f "tokens=2,*" %%A in ('reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\%%P" /ve 2^>nul ^| findstr /i "REG_SZ"') do if exist "%%B" set "BR=%%B"
  )
)
if not defined BR if exist "%LocalAppData%\Google\Chrome\Application\chrome.exe" set "BR=%LocalAppData%\Google\Chrome\Application\chrome.exe"
if not defined BR if exist "%ProgramFiles%\Google\Chrome\Application\chrome.exe" set "BR=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not defined BR if exist "%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe" set "BR=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
if not defined BR if exist "%LocalAppData%\Yandex\YandexBrowser\Application\browser.exe" set "BR=%LocalAppData%\Yandex\YandexBrowser\Application\browser.exe"
if not defined BR if exist "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe" set "BR=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not defined BR if exist "%ProgramFiles%\Microsoft\Edge\Application\msedge.exe" set "BR=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
if defined BR ( start "" "!BR!" "!URL!" ) else ( start "" "!URL!" )
exit /b