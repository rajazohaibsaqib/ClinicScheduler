# Clinic Scheduler

Professional, minimal appointment booking app built with Django.

## Overview

Clinic Scheduler is a small Django application that provides a simple interface to list doctors and book appointments. It demonstrates core Django patterns including models, forms, templates, and URL routing.

## Features

- List available doctors
- Book an appointment for a selected doctor (patient name, email, date)
- Simple confirmation page after successful booking

## Tech Stack

- Python 3. (Tested with Python 3.11+)
- Django 5.x
- SQLite (default development database)

## Project Structure

- `clinic/` — Django project configuration
  - `settings.py` — project settings
  - `urls.py` — project URL routes
- `appointments/` — main application
  - `models.py` — `Doctor` and `Appointment` models
  - `froms.py` — `AppointmentForm` model form (note: file name typo)
  - `views.py` — view functions for listing doctors and booking
  - `urls.py` — app URL routes
  - `templates/` — HTML templates used by the views

## Quickstart (Development)

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install django
```

3. Apply migrations and create a superuser (optional):

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Run the development server:

```powershell
python manage.py runserver
```

5. Visit `http://127.0.0.1:8000/` to see the doctor list. Use the admin at `http://127.0.0.1:8000/admin/` to add `Doctor` records.


## Contribution

Contributions are welcome. Please open an issue or submit a pull request with a clear description of the change. For larger changes, open an issue first to discuss.

## License

This project is provided as-is for instructional purposes. Add a license file if you plan to open-source it.
