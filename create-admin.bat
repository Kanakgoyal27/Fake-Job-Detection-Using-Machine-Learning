@echo off
cd /d "%~dp0"
set DJANGO_DEBUG=1
if not exist .venv\Scripts\python.exe (echo Run start-windows.bat first. & pause & exit /b 1)
.venv\Scripts\python.exe manage.py createsuperuser
pause
