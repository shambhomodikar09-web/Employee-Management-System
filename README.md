# Employee Management

A Django employee directory with employee creation, editing, deletion, and search.

## Run locally

1. Create and activate a virtual environment.
2. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Apply database migrations and start the development server:

   ```powershell
   python manage.py migrate
   python manage.py runserver
   ```

4. Open http://127.0.0.1:8000/.

The local database is SQLite and is intentionally excluded from Git. The app creates
it automatically when migrations run.

## Deployment configuration

Set `DJANGO_SECRET_KEY` to a long, random secret, set `DJANGO_DEBUG=False`, and set
`DJANGO_ALLOWED_HOSTS` to a comma-separated list of the hostnames serving the app.
Never commit real secrets or `.env` files.
