# Personal Portfolio API & Website

## Goal
A small, hosted playground to showcase a candidate's profile information via a simple API and a minimal frontend.

## Architecture
- **Backend:** Python Flask API
- **Database:** SQLite
- **Frontend:** Plain HTML, CSS, and JavaScript
- **Hosting:** To be deployed on a service like Heroku or Render.

## Setup (Local)

### 1. Backend
1.  Navigate to the `backend` directory.
2.  Install dependencies: `pip install -r requirements.txt`.
3.  Run the server: `flask run`. The API will be available at `http://127.0.0.1:5000`.

### 2. Frontend
1.  Open `frontend/index.html` in your web browser.
2.  The JavaScript code will automatically connect to the local backend.

## Setup (Production)
1.  Create a `requirements.txt` file in the `backend` folder by running `pip freeze > requirements.txt`.
2.  Create a GitHub repository and push your code.
3.  Use a hosting service (e.g., Render) and connect it to your GitHub repo.
4.  Configure the service to run `gunicorn app:app`.

## Database Schema
- The database is a single SQLite table named `profile` with a column `data` that stores a JSON string of the full profile. This simplifies the schema for a single-user application.

## Sample `curl` Commands
- **GET Profile:** `curl -X GET http://127.0.0.1:5000/profile`
- **GET Projects (filtered):** `curl -X GET "http://127.0.0.1:5000/projects?skill=python"`
- **GET Health:** `curl -X GET http://127.0.0.1:5000/health`
- **UPDATE Profile:** `curl -X PUT -H "Content-Type: application/json" -d @profile.json http://127.0.0.1:5000/profile` (where `profile.json` is a file with new profile data)

## Known Limitations
- The API is designed for a single user; it does not support multiple profiles or user authentication.
- The `search` endpoint performs a simple text search and is not optimized for performance on large datasets.

