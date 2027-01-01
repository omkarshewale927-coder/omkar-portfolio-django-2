# Omkar Portfolio (Django, dynamic)

## Windows (PowerShell) - local run
    cd omkar_portfolio_django
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed_portfolio
    python manage.py createsuperuser
    python manage.py runserver
Site: http://127.0.0.1:8000/    Admin: http://127.0.0.1:8000/admin/

## Admin madhun badal
Profile (photo, resume PDF, about, links), Skill groups, Education, Experience,
Projects (GitHub link), Achievements, Certificates (image upload).
Save kela ki site var lagech update. Contact messages "Contact messages" madhe distat.

## Deploy
PythonAnywhere (free) sope ahe, uploaded files permanent rahtat.
Env vars: SECRET_KEY, DEBUG=0, ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS=https://<domain>
Commands: migrate, seed_portfolio, createsuperuser, collectstatic
