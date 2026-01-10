@echo off
echo ========================================
echo Starting Firewall Simulator Services
echo ========================================
echo.

REM Start Rule Service
start "Rule Service (Port 8001)" cmd /k "cd rule-service && uvicorn main:app --port 8001 --reload"
timeout /t 2 /nobreak >nul

REM Start Traffic Service
start "Traffic Service (Port 8002)" cmd /k "cd traffic-service && uvicorn main:app --port 8002 --reload"
timeout /t 2 /nobreak >nul

REM Start Engine Service
start "Engine Service (Port 8003)" cmd /k "cd engine-service && uvicorn main:app --port 8003 --reload"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo All services started!
echo ========================================
echo.
echo Rule Service:    http://localhost:8001
echo Traffic Service: http://localhost:8002
echo Engine Service:  http://localhost:8003
echo.
echo Frontend:        http://localhost:8001
echo Swagger Docs:    http://localhost:8001/docs
echo.
echo Press any key to open the application...
pause >nul

start http://localhost:8001

echo.
echo Services are running. Close this window to stop all services.
pause