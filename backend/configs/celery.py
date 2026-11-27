import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'configs.settings')
app = Celery('settings')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()
app.conf.beat_schedule = {
    'update_currency_daily':{
        'task': 'core.tasks.update_currency_task.update_currency_task',
        'schedule': crontab(hour=0, minute=0),
    },
    'expire_subscription_daily':{
        'task': 'apps.product.tasks.subscription_task.expire_subscriptions_task',
        'schedule': crontab(hour=0, minute=0),
    }


}

