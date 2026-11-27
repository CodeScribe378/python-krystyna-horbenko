from django.db import models


class RoleChoice(models.TextChoices):
    BUYER = 'buyer'
    SELLER = 'seller'
    MANAGER = 'manager'
    ADMIN = 'admin'


class AccountTypeChoice(models.TextChoices):
    BASE = 'base'
    PREMIUM = 'premium'