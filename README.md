# Modern Public Secondary School - School Management System (Django)

This is a ready-to-run Django project prepared for **Modern Public Secondary School**.

## Quick features included
- Django project and `core` app with models: Student, Teacher, Parent, Classroom, Attendance, Exam, Result, Fee, Notice.
- Basic templates (home, about, contact) using a classic blue & white theme.
- Admin configured to manage core models.

## Included contact info / theme
- School Name: Modern Public Secondary School
- Address: Sheetalnagar-10, Nepalgunj
- Email: email.Modernschool240@gmail.com
- Theme: Classic School (Blue & White)

## Run locally (development)
1. Install Python 3.9+ and pip.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows (PowerShell)
   ```
3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Run migrations and create superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Start the dev server:
   ```bash
   python manage.py runserver
   ```
6. Visit http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ for Django admin.

## Production / Deployment notes
- This project uses SQLite for ease. For production, switch to PostgreSQL and set proper `DATABASES` in `mpss/settings.py`.
- Set the environment variable `DJANGO_SECRET_KEY` to a secure key.
- Set `DJANGO_DEBUG=False` and `DJANGO_ALLOWED_HOSTS` to your domain.
- Configure static files collection:
  ```bash
  python manage.py collectstatic
  ```
- A basic `Procfile` and `gunicorn` are included; adapt for your host (Render, Railway, PythonAnywhere, DigitalOcean).

## Files
- `mpss/` - Django project
- `core/` - main app
- `templates/` - project-level templates (app templates are under core/templates/core/)
- `static/` - static assets (css)

## Support
If you want, I can:
- Add full authentication & role-based dashboards (Admin/Teacher/Student/Parent).
- Implement attendance UI, fee payments, exam/result entry, assignment uploads.
- Prepare a deployment-ready setup for Render/Heroku with PostgreSQL.

Enjoy! 🚀
