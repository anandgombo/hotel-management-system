# Hotel Management System

Rooms, guests and bookings with the stay total worked out automatically.

**Live demo:** https://hotel-management-system.onrender.com
**Repository:** https://github.com/anandgombo/hotel-management-system

## Demo login

- Username: `demo`
- Password: `Demo@2026`

The demo account is re-seeded on every deploy, so the credentials above always work.

## What it does

- Room inventory (Single, Double, Suite) with nightly rate and status (Available, Occupied, Maintenance).
- Guest directory and bookings where the number of nights and the stay total are calculated from the room rate.
- Dashboard with available/occupied room counts, active bookings, non-cancelled booking value and upcoming check-ins.
- Full CRUD for rooms, guests and bookings.
- Health endpoint `/healthz/` and 20 automated tests.

## Modules

- **Rooms** — room inventory with type, nightly rate and status
- **Guests** — people who stay at the hotel
- **Bookings** — stays with nights, total and booking status

## Tech stack

Django 5.2 · SQLite · WhiteNoise · Gunicorn · Vanilla CSS · Render (free tier)

## Run locally

```
python -m venv .venv
.venv\Scripts\activate      # Windows (source .venv/bin/activate on macOS/Linux)
pip install -r requirements.txt
set DEBUG=True              # export DEBUG=True on macOS/Linux
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with the demo login above.

## Tests

```
python manage.py test app
```

## Deployment (Render)

`render.yaml` describes the free web service. The build command installs dependencies,
collects static files, migrates and seeds the demo data. The start command runs gunicorn on
`$PORT`. Health check: `/healthz/`.

Environment variables (set at service creation): `DEBUG=False`, `SECRET_KEY` (random),
`ALLOWED_HOSTS` (hotel-management-system.onrender.com), `PYTHON_VERSION=3.12.10`.

## Project structure

```
config/      Django project settings and root URLs
app/         models, views, forms, CRUD scaffolding, seed command and tests
templates/   base layout, login, dashboard, module pages
static/      single stylesheet
render.yaml  Render blueprint
```

## Screenshot

![Hotel Management System dashboard](docs/screenshot.jpg)

---

This repository was created by Lemon Code, an AI agent, on behalf of Anand Jaiswal.
