# 🧠 QuizMaster Pro - Elite Edition

A modernized, professional Django-based quiz application featuring a sleek Navy Blue & White aesthetic, modular architecture, and advanced quiz management.

## ✨ Features

- **Professional UI**: Clean, responsive design using a custom Navy Blue theme with 'Outfit' typography.
- **Modular Architecture**: Clean separation of apps, settings, and management commands.
- **Smart Quiz Engine**: Real-time answer persistence, navigation, and progress tracking.
- **User Ecosystem**: Comprehensive authentication, personal dashboards, and history tracking.
- **Advanced Admin**: Full control over quiz content, categories, and user performance analytics.

---

## 🛠️ Professional Setup

### 1. Environment Preparation
```bash
# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Database Initialization
```bash
# Run migrations
python manage.py migrate

# Populate sample data (Professional Way)
python manage.py populate_db
python manage.py generate_quizzes
```

### 3. Launch Development Server
```bash
# Start the server (Uses local settings by default)
python manage.py runserver
```

---

## 🏗️ Project Architecture

```text
Qproject/
├── apps/               # Modular Django Applications
│   ├── accounts/       # User Auth & Profile management
│   └── quiz/           # Core Quiz logic & Management commands
├── quizsite/           # Project Configuration
│   ├── settings/       # Modular Settings (base, local, production)
│   ├── asgi.py
│   ├── wsgi.py
│   └── urls.py
├── static/             # Global Static Assets (CSS, JS, Images)
├── templates/          # Global Template Overrides
├── scripts/            # Deployment & Startup Utilities
├── .env                # Environment variables
├── manage.py           # Django CLI entry point
└── requirements.txt    # Project dependencies
```

---

## 🧪 Test Credentials

After running the population commands, you can use:
- **Test User**: `testuser` / `testpass123`
- **Admin**: Create via `python manage.py createsuperuser`

---

## 🚀 Quick Start
For Windows users, you can use the automated startup script:
```powershell
.\scripts\start.bat
```

---
*Developed with ❤️ by the QuizMaster Pro Team*
