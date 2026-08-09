import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

app = Celery("myproject")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()


@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')


my_celery_beat_schedule = {
    "say_hello": {
        "task": "myapp.tasks.say_hello",
        "schedule": crontab(minute="*/1"),
    },
}
app.conf.beat_schedule = my_celery_beat_schedule