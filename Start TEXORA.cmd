@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo The Python environment is missing. See README.md for setup.
    pause
    exit /b 1
)
echo Starting TEXORA. Keep this window open.
echo Open http://127.0.0.1:8000/ after Django reports it is running.
echo.
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000 --noreload
echo.
echo Django stopped. See the message above for details.
pause
