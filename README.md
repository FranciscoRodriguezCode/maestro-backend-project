Backend project for Maestro course. Initial setup and Git practice.

# Backend Project

This project is set up to help you view your habits, and what times of day are best for you to do them.

## Setup

- Python: 3.15.2
- Create and activate virtual environment:
  - `python -m venv .venv`
  - `source .venv/bin/activate`  (on Linux/macOS)
- Install dependencies:
  - `pip install -r requirements.txt`
- Run the app:
  - `python run.py`
  - (or `flask run` if that’s what you actually use)

## Environment variables

This project uses a `.env` file. See `.env.example` for the keys:

- `DATABASE_URL` – SQLite URL for the dev database (default `sqlite:///dev.db`)
- `JWT_SECRET` – secret key for signing JWTs

Put real values in `.env`. Do **not** commit `.env`.

## Migrations

Migrations are **not set up yet** for this project.  
The development database is created automatically as `instance/dev.db` when the app runs.