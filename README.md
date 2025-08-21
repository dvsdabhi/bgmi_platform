# BGMI Custom Room — Django

Features:
- List matches, show UPI ID + QR image
- Players submit payment proof screenshot
- Staff login (Django auth) + Dashboard to verify/reject
- Shows Room ID/Password to VERIFIED entries in dashboard

## Quick Start (Local)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser  # make yourself staff

# OPTIONAL: add a match from Django admin at /admin
python manage.py runserver
```

- Open http://127.0.0.1:8000
- Admin Dashboard: http://127.0.0.1:8000/login (use superuser)
- Upload your UPI QR as an image on Match create/edit

## Deploy (Generic)
- Set `DEBUG=False` and configure `ALLOWED_HOSTS`
- Use `gunicorn` with `bgmi_site.wsgi`
- Serve static files via `whitenoise` or your web server
- Ensure `MEDIA_ROOT` is writable (for payment screenshot uploads)