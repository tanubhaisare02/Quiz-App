@echo off
echo Starting Quiz Website...
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Running migrations...
python manage.py makemigrations
python manage.py migrate
echo.
echo Populating database with sample data...
python populate_db.py
echo.
echo Starting development server...
echo Open http://127.0.0.1:8000/ in your browser
echo.
python manage.py runserver