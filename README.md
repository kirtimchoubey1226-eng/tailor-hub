# Tailor Hub (first version)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver
Open http://127.0.0.1:8000. Sign up once as a tailor (tick the box) and once as a customer.
Before going online: set DEBUG=0, SECRET_KEY and ALLOWED_HOSTS, and arrange HTTPS and static file serving.
