@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3 -m venv .venv || goto fail
)
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto fail
if not exist .local-secret .venv\Scripts\python.exe -c "import secrets; from pathlib import Path; Path('.local-secret').write_text(secrets.token_urlsafe(48))" || goto fail
set /p DJANGO_SECRET_KEY=<.local-secret
set DJANGO_DEBUG=1
.venv\Scripts\python.exe manage.py migrate --noinput || goto fail
.venv\Scripts\python.exe setup_admin.py || goto fail
.venv\Scripts\python.exe manage.py check || goto fail
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
exit /b %errorlevel%
:fail
echo Setup failed. Copy the error above for troubleshooting.
pause
exit /b 1
