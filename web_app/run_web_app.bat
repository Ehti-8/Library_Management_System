@echo off
echo ==============================================
echo Running Library Management System Web App
echo ==============================================

echo Checking dependencies...
python -m pip install -r requirements.txt > nul 2>&1

echo.
echo Starting Web Application...
echo Please open your browser and go to http://127.0.0.0:5000 or http://localhost:5000
echo.
python app.py
pause
