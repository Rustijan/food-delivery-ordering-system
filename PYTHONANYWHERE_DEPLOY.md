# Deploying FreshRoute to PythonAnywhere

These steps work on a free account. Replace `yourusername` with your PythonAnywhere username everywhere.

## 1. Get the code

Open a **Bash console** and run:

```bash
git clone https://github.com/Rustijan/food-delivery-ordering-system.git
cd food-delivery-ordering-system
```

## 2. Install the dependencies

Django 6 needs Python 3.12 or newer.

```bash
mkvirtualenv freshroute --python=python3.13
pip install --no-cache-dir -r requirements.txt
```

If Python 3.13 isn't found, go to **Account > System image**, switch to `innit`, open a new console and try again.

## 3. Create the production `.env`

This writes the file with a new random secret key:

```bash
cat > .env <<EOF
SECRET_KEY='$(python -c "import secrets; print(secrets.token_urlsafe(50))")'
DEBUG=False
ALLOWED_HOSTS=$USER.pythonanywhere.com
CSRF_TRUSTED_ORIGINS=https://$USER.pythonanywhere.com
SECURE_SSL_REDIRECT=True
USE_SQLITE=True
EOF
```

## 4. Set up the database and static files

```bash
python manage.py migrate
python manage.py populate_demo_data
python manage.py seed_reviews
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

Use a long, unique password for the superuser, because the admin page is public.

## 5. Configure the web app

On the **Web** tab, choose **Add a new web app > Manual configuration > Python 3.13**, then set:

| Setting | Value |
| --- | --- |
| Source code | `/home/yourusername/food-delivery-ordering-system` |
| Virtualenv | `freshroute` |
| Static files: `/static/` | `/home/yourusername/food-delivery-ordering-system/staticfiles` |
| Static files: `/media/` | `/home/yourusername/food-delivery-ordering-system/media` |
| Force HTTPS | Enabled |

Open the **WSGI configuration file** linked on the same tab and replace its contents with:

```python
import os
import sys

path = '/home/yourusername/food-delivery-ordering-system'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'FreshRoute.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Save it, then click **Reload** on the **Web** tab.

## Updating the site

```bash
cd ~/food-delivery-ordering-system
workon freshroute
git pull
pip install --no-cache-dir -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

Then click **Reload** on the **Web** tab.

If the site shows an error, check the **error log** linked on the **Web** tab.
