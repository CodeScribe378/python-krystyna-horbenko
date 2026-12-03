from django.contrib.auth import get_user_model

from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from apps.product.models import ProductModel, SubscriptionModel
from apps.user.serializers import AccountProfileSerializer

UserModel = get_user_model()
class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductModel
        fields = ('id', 'name', 'type', 'slug','description','price', 'currency', 'duration_days', )
        extra_kwargs = {
            "name": {
                'validators': [UniqueValidator(queryset=ProductModel.objects.all(),
                                               message='Продукт з такою назвою вже існує.')],
                'error_messages': {
                    'max_length': "Назва не може містити більше 20 символів"
                }
            },
            "slug": {
                'validators': [
                    UniqueValidator(queryset=ProductModel.objects.all(), message='slug з такою назвою вже існує.')],
                'error_messages': {
                    'max_length': "Назва slug не може містити більше 20 символів"
                }
            },
            "currency": {
                'error_messages': {
                    'invalid_choice': "Доступні валюти: UAH, USD, EUR"
                }
            },
            "type": {
                'error_messages': {
                    'invalid_choice': "Такий тип продукту не підтримується."
                }
            },

        }

    def validate(self, attrs):
        price = attrs.get('price')
        duration_days = attrs.get('duration_days')
        if  price is not None and price <= 0:
            raise serializers.ValidationError("Ціна продукту не може бути меншою або дорівнювати нулю.")
        if  duration_days is not None and duration_days <= 0:
            raise serializers.ValidationError("Тривалість повинна бути більшою за 0.")
        return attrs



class UserProfileSubscriptionSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='profile.name')
    surname = serializers.CharField(source='profile.surname')
    class Meta:
        model = UserModel
        fields= ('name', 'surname',)


class SubscriptionSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    user = UserProfileSubscriptionSerializer(read_only=True)
    account_type = AccountProfileSerializer(read_only=True)
    class Meta:
        model = SubscriptionModel
        fields = ('id', 'user', 'account_type','product', 'start_date', 'end_date', 'is_active',)
        read_only_fields = ('id', 'start_date', 'end_date','is_active', )
