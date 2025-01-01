import os

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

MEDIA_URL = '/media/'

MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

STATIC_URL = '/static/'

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

def get_secret(secret_id, backup=None):
    return os.getenv(secret_id, backup)
if get_secret('PIPELINE') == 'production':
    DEBUG = False
    from .production import *
else:
    DEBUG = True
    from .local import *