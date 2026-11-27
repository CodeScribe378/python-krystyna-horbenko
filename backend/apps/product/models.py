from django.contrib.auth import get_user_model
from django.db import models

from core.choices.currency_choices import CurrencyChoice
from core.models import BaseModel

from apps.product.choices import ProductTypeChoices

UserModel = get_user_model()
class ProductModel(BaseModel):
    class Meta:
        db_table = "products"
    name = models.CharField(max_length=20, unique=True)
    type = models.CharField(choices=ProductTypeChoices.choices, max_length= 20)
    slug = models.SlugField(max_length=20, unique=True)
    description = models.TextField()
    price = models.FloatField()
    currency = models.CharField(max_length=3, choices=CurrencyChoice.choices)
    duration_days = models.IntegerField()

class SubscriptionModel(BaseModel):
    class Meta:
        db_table = "subscriptions"
        ordering = ("-id",)
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE, related_name='subscriptions_product')
    product = models.ForeignKey(ProductModel,on_delete=models.PROTECT, related_name='subscriptions')
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=False)



