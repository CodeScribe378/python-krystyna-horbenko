from django.contrib.auth import get_user_model

from rest_framework import serializers

from apps.payment.models import PaymentModel
from apps.product.models import ProductModel

UserModel = get_user_model()
class ProductShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductModel
        fields = ('id', 'name')

class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = ('id','email','global_role',)

class PaymentSerializer(serializers.ModelSerializer):
    user = UserShortSerializer(read_only=True)
    product = ProductShortSerializer(read_only=True)
    class Meta:
        model = PaymentModel
        fields = ('id', 'product','amount', 'currency','status', 'user', 'created_at', 'updated_at',)
        read_only_fields = ('id', 'amount', 'currency', 'status',  'created_at', 'updated_at',)


class PersonalPaymentSerializer(serializers.ModelSerializer):
    product = ProductShortSerializer(read_only=True)
    class Meta:
        model = PaymentModel
        fields = ('id','product','amount', 'currency','status', 'created_at', 'updated_at',)
        read_only_fields = ( 'id','amount', 'currency', 'status',  'created_at', 'updated_at',)
