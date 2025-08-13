# Django User Portal (Bootstrap)

**Features**
- Custom User (Patient/Doctor) with profile pic + address
- Signup with password confirmation
- Login with role-based redirects to dashboards
- Bootstrap 5 styled pages
- Media served in development

## Run
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
Admin:
```bash
python manage.py createsuperuser
```
