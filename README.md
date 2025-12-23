# Rentify

A Django-based backend for a vehicle rental platform. This repository contains a Django project with apps for users, vehicles, bookings, payments, trips, ratings and an admin panel.

This README explains how to set up the development environment, configure Postgres, install dependencies, run migrations, and start the development server.

**Project layout (important files)**

- `manage.py` - Django management entrypoint
- `backend/settings.py` - Django settings (database, installed apps, REST framework config)
- `env/` - project's Python virtual environment (if present)
- apps: `users`, `vehicles`, `bookings`, `payments`, `trips`, `ratings`, `adminpanel`

## Requirements

- Python 3.12+
- PostgreSQL (for development if using Postgres settings)
- `virtualenv` or the included `env/` virtual environment

## Quick start (recommended)

1. Open a terminal in the repository root (where `manage.py` lives).
2. Activate the project's virtualenv (if `env/` exists):

```bash
source env/bin/activate
```

3. Install dependencies (if you don't have them installed in the venv):

```bash
# Install known dependencies used by the project
pip install Django==5.2.8 djangorestframework==3.16.1 djangorestframework-simplejwt==5.5.1 django-cors-headers psycopg2-binary pillow
# OR if you have a requirements file
pip install -r requirements.txt
```

4. Create (or ensure) the Postgres database and user. Example using `psql`:

```sql
-- Run as a postgres user in the shell
ALTER USER postgres WITH PASSWORD 'Prince@123';
CREATE DATABASE rentifydb;
```

From shell (once DB user/password are set):

```bash
# Example: verify you can connect (adjust user/host as needed)
psql -U postgres -h localhost -d rentifydb
```

5. Verify database settings in `backend/settings.py`. The project currently uses:

```py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'rentifydb',
        'USER': 'postgres',
        'PASSWORD': 'Prince@123',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

6. Run migrations and create a superuser:

```bash
# Using the project's virtualenv python (preferred)
./env/bin/python manage.py migrate
./env/bin/python manage.py createsuperuser
# or if venv is active
python manage.py migrate
python manage.py createsuperuser
```

7. Start the development server:

```bash
./env/bin/python manage.py runserver
# or
python manage.py runserver
```

8. Run tests:

```bash
./env/bin/python manage.py test
```

## If you see `ModuleNotFoundError: No module named 'rest_framework'`

- Make sure you ran migrations using the project's virtualenv Python (see step 6).
- If the package is missing, install it into the virtualenv:

```bash
./env/bin/pip install djangorestframework django-cors-headers djangorestframework-simplejwt
./env/bin/python manage.py migrate
```

## Generating a `requirements.txt`

If you set up the virtualenv and installed packages, create a `requirements.txt` for future use:

```bash
pip freeze > requirements.txt
```

## Environment / Security notes

- `DEBUG` is `True` in `backend/settings.py` for development; set it to `False` in production.
- `SECRET_KEY` is currently stored in `backend/settings.py` — for production, move it to an environment variable and avoid committing it.
- Consider moving DB credentials to environment variables or a `.env` file and updating `backend/settings.py` to read from env.

## Contributing

- Fork the repo, create a feature branch, open a pull request with clear description and tests when applicable.

## Troubleshooting

- If migrations fail due to DB connectivity, verify Postgres is running and that `postgres` user can access `rentifydb`.
- Use `./env/bin/pip list` to confirm packages installed in the venv.

## Contact

For help, open an issue or reach out to the repository owner.

---

Generated: basic README to get local development running. Update DB credentials and secret management for production use.

# Rentify
