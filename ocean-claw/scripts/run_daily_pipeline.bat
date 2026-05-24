@echo off
REM OICASA Daily Pipeline Launcher
REM Called by Windows Task Scheduler daily at 06:00 UTC

set PIPELINE_DIR=C:\Users\streaming\Desktop\DataVizChallengeV3
set LOG_FILE=%PIPELINE_DIR%\ocean-claw\logs\pipeline_daily.log
set VENV_PYTHON=%PIPELINE_DIR%\venv\Scripts\python.exe

echo [%DATE% %TIME%] OICASA Pipeline starting >> "%LOG_FILE%" 2>&1

REM Step 1: Fetch Copernicus data
echo [%DATE% %TIME%] Step 1: Fetching Copernicus data... >> "%LOG_FILE%" 2>&1
"%VENV_PYTHON%" "%PIPELINE_DIR%\fetch_realtime_data.py" >> "%LOG_FILE%" 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [%DATE% %TIME%] WARNING: Fetch had errors, continuing... >> "%LOG_FILE%" 2>&1
)

REM Step 2: Run ocean-claw pipeline
echo [%DATE% %TIME%] Step 2: Processing data... >> "%LOG_FILE%" 2>&1
"%VENV_PYTHON%" "%PIPELINE_DIR%\ocean-claw\scripts\pipeline.py" >> "%LOG_FILE%" 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [%DATE% %TIME%] WARNING: Pipeline had errors, continuing... >> "%LOG_FILE%" 2>&1
)

REM Step 3: Update web dashboard
echo [%DATE% %TIME%] Step 3: Updating web dashboard... >> "%LOG_FILE%" 2>&1
"%VENV_PYTHON%" "%PIPELINE_DIR%\ocean-claw\scripts\web_updater.py" >> "%LOG_FILE%" 2>&1

echo [%DATE% %TIME%] OICASA Pipeline complete >> "%LOG_FILE%" 2>&1
