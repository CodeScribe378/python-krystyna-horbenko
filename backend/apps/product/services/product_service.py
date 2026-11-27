from rest_framework.exceptions import ValidationError

from apps.payment.choices import PaymentStatusChoice
from apps.payment.models import PaymentModel
from apps.product.choices import ProductTypeChoices
from apps.product.handlers import PRODUCT_HANDLERS
from apps.product.services.subscription_service import SubscriptionService


class ProductService:
    @staticmethod
    def check_access(user, product):
        if PaymentModel.objects.filter(
                user=user,
                product=product,
                status=PaymentStatusChoice.PENDING,
        ).exists():
            raise ValidationError({
                "detail": "У вас вже є непідтверджений платіж для цього продукту."
            })
        handler = PRODUCT_HANDLERS.get(product.slug)
        if handler:
            handler.check_access(user)

    @staticmethod
    def activate_product(user, payment):
        product = payment.product
        if product.type == ProductTypeChoices.SUBSCRIPTION:
            return SubscriptionService.confirm_payment(user, payment)

        return None


