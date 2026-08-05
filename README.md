# Expense Tracker (Flask)

A small Flask web application to track personal expenses with user accounts, categories and a lightweight SQLite backend.

## Features
- User registration and login (hashed passwords)
- Add / list / delete expenses
- Dashboard with category breakdown and totals
- Simple HTML templates using Flask-WTF forms

## Prerequisites
- Python 3.11+ (project virtualenv included for reference)
- Git (optional)

## Quick setup (Windows)

1. Create and activate a virtual environment (optional if you have `flask-env`):

```powershell
python -m venv flask-env
& "./flask-env/Scripts/Activate.ps1"
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create an `.env` file in the project root with the following values (example):

```
APP_SECRET_KEY=replace_with_a_strong_secret_key
```

Generate a secret key in Python with:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

4. Initialize the database (one of the two options below):

- Option A — let the app create the tables automatically on first run (recommended for development): the app calls `db.create_all()` when started in `__main__`.

- Option B — create the DB explicitly with the helper script:

```powershell
& "./flask-env/Scripts/python.exe" "create_db.py"
```

Both approaches create `expense.db` in the project root (SQLite) with the `user` and `expense` tables.

5. Run the app:

```powershell
& "./flask-env/Scripts/python.exe" "app.py"
```

Navigate to http://127.0.0.1:5000/ in your browser.

## Useful commands
- Run tests (if added) or run the app in debug mode: `python app.py` (debug=True is enabled in development code)
- Recreate the DB (drops not implemented — to wipe, delete `expense.db` then re-run `create_db.py`)

## Environment/Configuration
- `APP_SECRET_KEY` (required for session, CSRF and flash messages)
- `SQLALCHEMY_DATABASE_URI` is set to `sqlite:///expense.db` by default in `app.py`.

## Project structure

```
R:/Expense Tracker/
├─ app.py           # main Flask app and models
├─ create_db.py     # helper to create DB tables
├─ forms.py         # WTForms definitions
├─ requirements.txt
├─ templates/       # Jinja2 templates (home, register, login, dashboard, expenses, add_expense)
└─ static/          # css / js
```

## Notes
- This project is intended as a simple learning/demo app. For production you should:
  - Use a production-ready database (Postgres, MySQL) and proper migrations (Flask-Migrate / Alembic)
  - Configure secrets via a secure secrets manager
  - Disable debug mode and use a real WSGI server

## Contributing
- Feel free to open issues or submit PRs for features such as: pagination, edit expenses, export CSV, or add tests.

## License
MIT — see LICENSE (add if you want to include one)# Expense Tracker

A simple Flask-based expense tracking application that lets users register, log in, add expenses, and view their expense records. The app uses Flask, Flask-SQLAlchemy, Flask-WTF, and SQLite.

## Features

- User registration and login
- Session-based authentication
- Add expenses with description, amount, category, and date
- Expense list and dashboard views
- Flash messages for user feedback

## Tech Stack

- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-WTF
- WTForms
- SQLite

## Project Structure

- app.py - Main Flask application and routes
- forms.py - WTForms form definitions
- create_db.py - Creates the SQLite database tables
- templates/ - HTML templates for the web pages
- static/ - CSS and JavaScript assets
- requirements.txt - Python dependencies

## Setup

1. Clone the repository
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
   On Windows:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file and add a secret key:
   ```env
   APP_SECRET_KEY=your_secret_key_here
   ```
5. Initialize the database
   ```bash
   python create_db.py
   ```
6. Run the app
   ```bash
   python app.py
   ```

## Usage

- Open http://127.0.0.1:5000/ in your browser
- Register for a new account
- Log in and start adding expenses

## Notes

- The app currently uses SQLite for local development.
- The database file will be created as `expense.db` in the project directory.
