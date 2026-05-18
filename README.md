# SkinSync – AI-Powered Beauty Product Recommendation System

SkinSync is an intelligent beauty products recommendation web application built with Django. It uses **KNN-based shade matching**, **ingredient analysis**, and **Google Gemini AI** to provide personalised foundation, concealer, and blush recommendations based on a user's skin tone, type, and concerns.

## Features

- 🎨 **Skin Tone Detection & Shade Matching** — KNN algorithm matches users to the closest product shades
- 🧪 **Ingredient-Aware Recommendations** — Filters products based on skin type and sensitivity
- 🤖 **AI Feedback Summarisation** — Google Gemini summarises user feedback for admin insights
- 📧 **OTP Email Verification** — Secure signup and password reset via Gmail SMTP
- 👤 **User Profiles** — Save skin profiles and view recommendation history
- 🛡️ **Admin Dashboard** — Manage products, shades, users, and view analytics

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 6.0 |
| Database | MySQL |
| ML | scikit-learn (KNN) |
| AI | Google Gemini API |
| Frontend | HTML, CSS, JavaScript |

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Kulwinder86/SkinSync.git
cd SkinSync
```

### 2. Create a Virtual Environment
```bash
python -m venv proenv
proenv\Scripts\activate    # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root with the following:
```env
SECRET_KEY=your-django-secret-key
DEBUG=True

DB_NAME=SkinSyncDB
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306

EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-gmail-app-password

GEMINI_API_KEY=your-gemini-api-key
```

### 5. Set Up the Database
```bash
cd MySkinSync
python manage.py migrate
python manage.py seed_foundation
python manage.py seed_shades
python manage.py seed_concealers
python manage.py seed_concealer_shades
python manage.py seed_blushes
python manage.py create_admin
```

### 6. Run the Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

## Project Structure
```
SkinSync/
├── .env                  # Environment variables (not tracked)
├── .gitignore
├── requirements.txt
├── README.md
└── MySkinSync/
    ├── manage.py
    ├── MySkinSync/       # Django project settings
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── mybeautyapp/      # Main application
        ├── models.py
        ├── views.py
        ├── urls.py
        ├── ml_engine.py
        ├── templates/
        ├── static/
        ├── migrations/
        └── management/
            └── commands/
```

## License

This project is developed as a Final Year academic project.
