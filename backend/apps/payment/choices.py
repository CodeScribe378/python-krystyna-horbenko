from django.db import models


class PaymentStatusChoice(models.TextChoices):
    PENDING = "pending"
    SUCCESS = "success"

