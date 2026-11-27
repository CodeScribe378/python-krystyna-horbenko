from django.db.transaction import atomic

from core.exceptions.payment_status_exception import PaymentStatusException

from apps.payment.choices import PaymentStatusChoice
from apps.product.services.product_service import ProductService


class PaymentConfirmService:

    @staticmethod
    @atomic
    def confirm_payment(user, payment):
        if payment.status != PaymentStatusChoice.PENDING:
            raise PaymentStatusException

        payment.status = PaymentStatusChoice.SUCCESS
        payment.save()

        return ProductService.activate_product(user, payment)