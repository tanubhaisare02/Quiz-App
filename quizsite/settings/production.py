import os
import dj_database_url
from .base import *

DEBUG = False

# Render sets RENDER_EXTERNAL_HOSTNAME, we'll allow that. Otherwise fallback to wildcard or specific domain.
ALLOWED_HOSTS_ENV = os.environ.get('ALLOWED_HOSTS')
if ALLOWED_HOSTS_ENV:
    ALLOWED_HOSTS = ALLOWED_HOSTS_ENV.split(',')
else:
    ALLOWED_HOSTS = ['*'] # Fallback, ideally you should set ALLOWED_HOSTS env var

if 'RENDER_EXTERNAL_HOSTNAME' in os.environ:
    ALLOWED_HOSTS.append(os.environ['RENDER_EXTERNAL_HOSTNAME'])

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('SECRET_KEY', SECRET_KEY)

# Database configuration: Use DATABASE_URL from environment for production DB
db_from_env = dj_database_url.config(conn_max_age=600, conn_health_checks=True)
if db_from_env:
    DATABASES['default'].update(db_from_env)

# Force HTTPS
SECURE_SSL_REDIRECT = os.environ.get('SECURE_SSL_REDIRECT', 'True') == 'True'
SESSION_COOKIE_SECURE = os.environ.get('SESSION_COOKIE_SECURE', 'True') == 'True'
CSRF_COOKIE_SECURE = os.environ.get('CSRF_COOKIE_SECURE', 'True') == 'True'
