@echo off
setlocal
title Speech Games - antivirus helper
net session >nul 2>&1
if %errorlevel% neq 0 (
  echo Requesting administrator rights...
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
set "PS1=%TEMP%\sg_av_%RANDOM%.ps1"
powershell -NoProfile -Command "$c=Get-Content -LiteralPath '%~f0' -Raw; $i=$c.IndexOf('#PSBEGIN'); Set-Content -LiteralPath '%PS1%' -Value $c.Substring($i) -Encoding UTF8"
powershell -NoProfile -ExecutionPolicy Bypass -File "%PS1%" "%~dp0"
del "%PS1%" >nul 2>nul
pause
exit /b
#PSBEGIN
param([string]$Dir)
$ErrorActionPreference="Continue"
function U([string]$s){ [regex]::Replace($s,'\\u([0-9a-fA-F]{4})',{param($m) [char][Convert]::ToInt32($m.Groups[1].Value,16)}) }
function Say([string]$s,[string]$c="Gray"){ Write-Host $s -ForegroundColor $c }
Say ""
Say (U '\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0430 \u0430\u043d\u0442\u0438\u0432\u0438\u0440\u0443\u0441\u0430 \u0434\u043b\u044f \u0438\u0433\u0440') "Cyan"
Say ""
$paths = @("C:\Games", "$env:USERPROFILE\Downloads", "$env:USERPROFILE\Desktop")
if($Dir){ $paths += (Resolve-Path -LiteralPath $Dir).Path }
$mp = Join-Path $env:ProgramFiles "Windows Defender\MpCmdRun.exe"
$hasDefender = $false
try{ Get-MpComputerStatus | Out-Null; $hasDefender = $true }catch{}
if($hasDefender){
  foreach($p in $paths){
    if(Test-Path -LiteralPath $p){
      try{ Add-MpPreference -ExclusionPath $p -ErrorAction Stop; Say ("exclusion added: " + $p) "Green" }
      catch{ Say ("exclusion failed: " + $p) "Yellow" }
    }
  }
  try{
    $threats = Get-MpThreat -ErrorAction SilentlyContinue | Where-Object {
      ($_.Resources -join " ") -match 'DragonRrr|MazeGirl|Games|portable'
    }
    if($threats){
      foreach($t in $threats){
        Say ("restoring: " + $t.ThreatName) "Yellow"
        if(Test-Path -LiteralPath $mp){ & $mp -Restore -ThreatID $t.ThreatID | Out-Null }
      }
      Say (U '\u0424\u0430\u0439\u043b\u044b \u0432\u043e\u0437\u0432\u0440\u0430\u0449\u0435\u043d\u044b \u0438\u0437 \u043a\u0430\u0440\u0430\u043d\u0442\u0438\u043d\u0430') "Green"
    } else {
      Say (U '\u0412 \u043a\u0430\u0440\u0430\u043d\u0442\u0438\u043d\u0435 \u043d\u0430\u0448\u0438\u0445 \u0444\u0430\u0439\u043b\u043e\u0432 \u043d\u0435 \u043d\u0430\u0439\u0434\u0435\u043d\u043e') "Gray"
    }
  }catch{ Say "restore step skipped" "Yellow" }
} else {
  Say (U 'Windows Defender \u043d\u0435 \u0430\u043a\u0442\u0438\u0432\u0435\u043d \u2014 \u0441\u043a\u043e\u0440\u0435\u0435 \u0432\u0441\u0435\u0433\u043e \u0441\u0442\u043e\u0440\u043e\u043d\u043d\u0438\u0439 \u0430\u043d\u0442\u0438\u0432\u0438\u0440\u0443\u0441') "Yellow"
  Say (U '\u041e\u0442\u043a\u0440\u043e\u0439 \u0435\u0433\u043e \u043a\u0430\u0440\u0430\u043d\u0442\u0438\u043d, \u0432\u043e\u0441\u0441\u0442\u0430\u043d\u043e\u0432\u0438 \u0444\u0430\u0439\u043b \u0438 \u0434\u043e\u0431\u0430\u0432\u044c \u043f\u0430\u043f\u043a\u0443 C:\Games \u0432 \u0438\u0441\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u044f') "White"
}
Say ""
Say (U '\u041b\u0443\u0447\u0448\u0435 \u0432\u0441\u0435\u0433\u043e \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u044c \u0432\u0435\u0440\u0441\u0438\u044e noinstall \u0441 Play.bat \u2014 \u0442\u0430\u043c \u043d\u0435\u0442 exe, \u043a\u043e\u0442\u043e\u0440\u044b\u0439 \u0443\u0434\u0430\u043b\u044f\u044e\u0442') "Cyan"