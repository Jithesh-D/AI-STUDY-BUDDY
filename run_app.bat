@echo off
cd /d "%~dp0"
echo Installing dependencies...
"C:/Users/DIWAKAR L/AppData/Local/Programs/Python/Python312/python.exe" -m pip install -r requirements.txt
echo.
echo Starting AI Study Buddy...
"C:/Users/DIWAKAR L/AppData/Local/Programs/Python/Python312/python.exe" app.py
pause
