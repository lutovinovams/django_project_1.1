"""Конфигурация экземпляра Celery для асинхронных и периодических задач проекта."""

import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project_1.settings')

app = Celery('django_project_1')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
