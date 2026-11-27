from django.contrib.auth import get_user_model
from django.db import models

from core.models import BaseModel

UserModel = get_user_model()

class CarBrandModel(BaseModel):
    class Meta:
        db_table = 'car_brands'
    name = models.CharField(max_length=20, unique=True)

class CarModel(BaseModel):
    class Meta:
        db_table = 'car_models'
        unique_together = ('name', 'brand')
    name = models.CharField(max_length=20)
    brand = models.ForeignKey(CarBrandModel, on_delete=models.CASCADE, related_name='models')

    def __str__(self):
        return f'{self.brand.name} = {self.name}'

class MissingCarMessageModel(BaseModel):
    class Meta:
        db_table = 'missing_model_messages'
        ordering = ('-id',)
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE, related_name='messages_to_admin')
    brand = models.CharField(max_length=20)
    model = models.CharField(max_length=20)
    message = models.TextField()


