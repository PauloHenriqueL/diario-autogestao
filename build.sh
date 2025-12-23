#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

# Coleta arquivos estáticos
python manage.py collectstatic --no-input

# Aplica migrações no banco de dados (Neon)
python manage.py migrate