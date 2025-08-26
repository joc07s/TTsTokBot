@echo off
setlocal
REM Añadir ffmpeg/bin del proyecto al PATH temporalmente
set PATH=%~dp0ffmpeg\bin;%PATH%

REM Activar el venv
call venv\Scripts\activate

REM Ejecutar el script
python main.py
pause
endlocal
