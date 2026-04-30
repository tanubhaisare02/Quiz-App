@echo off
echo ========================================
echo   QuizMaster Pro - Professional Startup
echo ========================================
echo.

:: Set settings module
set DJANGO_SETTINGS_MODULE=quizsite.settings.local

echo [1/4] Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing dependencies.
    exit /b %errorlevel%
)
echo.

echo [2/4] Running database migrations...
python manage.py makemigrations
python manage.py migrate
if %errorlevel% neq 0 (
    echo Error running migrations.
    exit /b %errorlevel%
)
echo.

echo [3/4] Populating database...
python manage.py populate_db
if %errorlevel% neq 0 (
    echo Error populating database.
    exit /b %errorlevel%
)
echo.

echo [4/4] Starting development server...
echo.
echo View your project at: http://127.0.0.1:8000/
echo.
python manage.py runserver