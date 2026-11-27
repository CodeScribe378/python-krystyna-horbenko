
from datetime import timedelta

from django.utils.timezone import now

from apps.product.handlers import PRODUCT_HANDLERS
from apps.product.models import SubscriptionModel


class SubscriptionService:
    @staticmethod
    def confirm_payment(user, payment):
        subscription = SubscriptionModel.objects.filter(user=user, product=payment.product, ).order_by(
            '-end_date').first()
        if subscription and not subscription.is_active and subscription.end_date < now():
            subscription.end_date = now() + timedelta(days=payment.product.duration_days)
            subscription.is_active = True
            subscription.save()
        else:
            subscription = SubscriptionModel.objects.create(user=user, product=payment.product, start_date=now(),
                                                            end_date=now() + timedelta(days=payment.product.duration_days), is_active=True)
        handler = PRODUCT_HANDLERS.get(subscription.product.slug)
        if handler:
            handler.activate(user)
        return subscription

    @staticmethod
    def expire_subscriptions():
        subscriptions = SubscriptionModel.objects.filter(is_active=True, end_date__lt=now())
        for subscription in subscriptions:
            subscription.is_active = False
            subscription.save()
            handler = PRODUCT_HANDLERS.get(subscription.product.slug)
            if handler:
                handler.deactivate(subscription)




