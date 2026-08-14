#!/bin/bash
set -e

echo "Применяю миграции..."
python manage.py migrate --noinput

echo "Проверяю наличие суперпользователя"
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', '1111')
    print('Superuser created!')
else:
    print('Superuser already exists')
"

echo "Запускаю сервер..."
python manage.py runserver 0.0.0.0:8000