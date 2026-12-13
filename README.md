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

Markdown

## Run with Docker Compose

### 1. Build the image

From the project root:

```bash
docker build -t backend-project:latest .

2. Start the app and database
Bash

docker compose up

This starts:

    web: the Flask app (Gunicorn, listening on port 8000)
    db: PostgreSQL 16 with data stored in the db_data named volume


The API will be available at:
Text

http://localhost:8000

3. Run database migrations

In another terminal, with the stack running:
Bash

docker compose exec web flask db upgrade

4. Quick verification

Register a user:
Bash

curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "composeUser",
    "password": "composePassword123"
  }'

Then log in:
Bash

curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "composeUser",
    "password": "composePassword123"
  }'

You should get back a JSON object with an access_token.

5. Data persistence

Data is stored in the db_data named volume, so it survives restarts:
Bash

docker compose down
docker compose up

Log in again with the same user; it should still work.