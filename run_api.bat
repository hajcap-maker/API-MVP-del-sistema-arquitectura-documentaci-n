@echo off
setlocal

echo ============================================
echo Iniciando API MVP de Solicitudes de Compra
echo ============================================

echo [1/4] Creando entorno virtual...
python -m venv .venv
if errorlevel 1 goto :error

echo [2/4] Activando entorno virtual...
call .venv\Scripts\activate.bat
if errorlevel 1 goto :error

echo [3/4] Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 goto :error

echo [4/4] Levantando API...
echo.
echo Swagger UI:
echo http://127.0.0.1:8000/docs
echo.
echo Presione CTRL+C para detener la API.
echo.
python -m uvicorn app.main:app --reload
exit /b 0

:error
echo.
echo Ocurrio un error al iniciar la API.
pause
exit /b 1
