Перейти в sh (у alpine-образов нет bash-консоли) образа: docker exec -it redis sh  

Перейти в Redis (через утилиту redis-cli внутри запущенного контейнера): redis-cli

Запус celery-worker (на Windows), где task - имя python-файла, в котором определено Celery-приложение: 
celery -A task worker --loglevel=info --pool=solo
Если запускаем в интегарции с Django, то нужно запускать не файл с celery app, а директорию (в __init__.py важно 
прописать нужный импорт) - важно чтобы settings.py был в одной директории с celery app файлом:
celery -A myproject worker --loglevel=info --pool=solo

Запуск flower, где myproject - имя приложения celery:
celery -A myproject flower

Запуск celery beat (myproject - директория с сelery app и django settings): 
celery -A myproject beat -l INFO --scheduler django_celery_beat.schedulers:DatabaseScheduler