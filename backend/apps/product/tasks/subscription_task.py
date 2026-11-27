from configs.celery import app

from apps.product.services.subscription_service import SubscriptionService


@app.task
def expire_subscriptions_task():
    SubscriptionService.expire_subscriptions()
