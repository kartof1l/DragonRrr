@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Установка офлайн-распознавания (Vosk)...
echo.
python -m pip install --user vosk websockets
if errorlevel 1 ( echo ОШИБКА pip & pause & exit /b 1 )
echo.
echo Скачиваю русскую модель (~45 МБ)...
powershell -Command "Invoke-WebRequest -Uri 'https://alphacephei.com/vosk/models/vosk-model-small-ru-0.22.zip' -OutFile 'model.zip'"
if not exist model.zip ( echo ОШИБКА загрузки & pause & exit /b 1 )
powershell -Command "Expand-Archive -Path 'model.zip' -DestinationPath '.' -Force"
for /d %%d in (vosk-model-small-ru-*) do if not exist model move /y "%%d" model >nul
del model.zip
echo.
echo Готово. Запускай игру через Играть.bat
pause