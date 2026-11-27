from django.contrib.auth import get_user_model
from django.db import models

from core.choices.currency_choices import CurrencyChoice
from core.models import BaseModel

from apps.payment.choices import PaymentStatusChoice
from apps.product.models import ProductModel

UserModel = get_user_model()

class PaymentModel(BaseModel):
    class Meta:
        db_table = 'payments'
        ordering = ('-id',)
    product = models.ForeignKey(ProductModel, on_delete=models.PROTECT, related_name='payments_product')
    amount = models.DecimalField(decimal_places=2, max_digits=10)
    currency= models.CharField(max_length=3,  choices=CurrencyChoice.choices,default = CurrencyChoice.EUR)
    status = models.CharField(max_length=7, choices = PaymentStatusChoice, default=PaymentStatusChoice.PENDING)
    user = models.ForeignKey(UserModel, on_delete=models.PROTECT, related_name='payments')









