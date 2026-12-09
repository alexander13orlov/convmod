@echo off
rem restart.bat - перезапуск ConvMod: завершает все запущенные копии и стартует текущий код
setlocal
cd /d "%~dp0"

echo Завершаю запущенные копии ConvMod...
taskkill /F /FI "WINDOWTITLE eq ConvMod*" >nul 2>&1
taskkill /F /IM ConvMod.exe >nul 2>&1

echo Запускаю ConvMod...
start /B "" ".venv\Scripts\pythonw.exe" main.py <nul >nul 2>&1
endlocal
