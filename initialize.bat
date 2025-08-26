@echo off
title Inicializando entorno Python...
echo ==========================================
echo   Creando entorno virtual con Python 3.11.9
echo ==========================================
echo.

REM Crear entorno virtual (carpeta venv)
python3.11 -m venv venv

REM Activar entorno virtual
call venv\Scripts\activate

REM Actualizar pip (opcional pero recomendado)
python -m pip install --upgrade pip

REM Instalar dependencias
pip install -r requirements.txt

echo.
echo ==========================================
echo   Instalación completada con éxito
echo ==========================================
echo.

REM Desactivar entorno virtual
deactivate

REM Eliminar este archivo .bat
echo Eliminando script inicializador...
del "%~f0"

pause
