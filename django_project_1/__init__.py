"""Инициализация пакета проекта и загрузка экземпляра Celery."""

from .celery import app as celery_app

__all__ = ('celery_app',)
