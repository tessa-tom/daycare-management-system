# Daycare Management System

Beginner-friendly Django project with parent registration, child profiles, daycare plans, booking requests, admin overview, attendance and child deactivation.

## Run on Windows
1. Extract this ZIP.
2. Open the inner `daycare_management_system` folder in VS Code (the folder containing `manage.py`).
3. Open Terminal > New Terminal.
4. Create/activate a virtual environment if needed:
   `python -m venv venv`
   `venv\Scripts\Activate.ps1`
5. Install Django: `python -m pip install -r requirements.txt`
6. Run migrations: `python manage.py migrate`
7. Create admin login: `python manage.py createsuperuser`
8. Start: `python manage.py runserver`
9. Open http://127.0.0.1:8000/

## Admin
Log in using the superuser account. The dashboard includes parent, child, plan and booking overviews. Use the Django admin at `/django-admin/` for detailed record management.

## Parent
Register using the website. Add child details, select an available plan, food option and time slot, then submit a booking. Booking requests are marked Pending until an admin approves or rejects them.

## Important
This ZIP does not include a database file. `python manage.py migrate` creates a fresh database. If you have an existing database with real records, make a backup of `db.sqlite3` before replacing project files. Do not delete that database.
