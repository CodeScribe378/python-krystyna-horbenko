from django.db import models


class ProductTypeChoices(models.TextChoices):
    SUBSCRIPTION = "subscription"