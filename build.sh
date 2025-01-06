#!/bin/bash
pip3 install -r requirements.txt

python manage.py makemigrations

python manage.py migrate

python manage.py create_default_superuser

python manage.py collectstatic --noinput  

