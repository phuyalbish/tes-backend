#!/bin/bash
echo "pyproject.toml to requirements.txt"
poetry export -f requirements.txt --output requirements.txt

echo "Installing dependencies"
pip3 install -r requirements.txt

echo "Collecting static files"
python3 manage.py collectstatic --no-input


echo "migrating database"
python3 manage.py makemigrations catalog
python3 manage.py migrate