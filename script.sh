#!/bin/bash

python manage.py makemigrations

python manage.py migrate

python manage.py create_default_superuser

python manage.py collectstatic --noinput  

# gunicorn --bind 0.0.0.0:8083 core.wsgi:application