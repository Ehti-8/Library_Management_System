@echo off
echo ==============================================
echo Running Library Management System in Docker
echo ==============================================

:: Find host IP for DISPLAY
FOR /F "tokens=4" %%a IN ('route print ^| findstr " 0.0.0.0.*0.0.0.0"') DO SET HOST_IP=%%a

echo Detected Host IP: %HOST_IP%
echo.
echo IMPORTANT: Please ensure VcXsrv (XLaunch) is running before continuing!
echo When launching XLaunch, you MUST check "Disable access control" on the Extra Settings screen.
echo.

echo Building the Docker image...
docker build -t library-management-system .

echo.
echo Ensuring database directory exists...
if not exist "%cd%\database" mkdir "%cd%\database"

echo.
echo Starting the application...
docker run --rm -it -e DISPLAY=%HOST_IP%:0.0 -v "%cd%\database:/app/database" library-management-system

pause
