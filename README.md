# Expense Tracker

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
