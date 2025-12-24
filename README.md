
# Quiz Website

A Django-based quiz application with user authentication and interactive quizzes.

## Features

- User registration and authentication
- Interactive quiz taking with navigation
- Real-time answer saving
- Quiz results and detailed feedback
- User dashboard with quiz history
- Admin panel for quiz management

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Superuser (Optional)**
   ```bash
   python manage.py createsuperuser
   ```

4. **Populate Database with Sample Data**
   ```bash
   python populate_db.py
   ```

5. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Test User

After running `populate_db.py`, you can use:
- Username: `testuser`
- Password: `testpass123`

## Usage

1. **Register/Login**: Create an account or login with existing credentials
2. **Browse Quizzes**: View available quizzes on the home page
3. **Take Quiz**: Click on a quiz to start taking it
4. **Navigate**: Use Previous/Next buttons or question overview to navigate
5. **Submit**: Complete the quiz and view your results
6. **Dashboard**: Check your quiz history and scores

## Admin Features

Access the admin panel to:
- Create and manage quizzes
- Add questions and choices
- View user attempts and answers
- Manage user accounts

## Project Structure

- `quiz/` - Main quiz application
- `accounts/` - User authentication
- `templates/` - HTML templates
- `quizsite/` - Django project settings
- `db.sqlite3` - SQLite database
- `populate_db.py` - Sample data script
=======
# Quiz-App
A full-stack Django Quiz Application with user authentication, dynamic quiz navigation, real-time answer storage, result analysis, and an admin dashboard for quiz and user management.
>>>>>>> 86b61573ad32604e2641c9b83cd4b4c064ac9604
