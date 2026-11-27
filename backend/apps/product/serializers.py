from django.contrib.auth import get_user_model

from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from apps.product.models import ProductModel, SubscriptionModel
from apps.user.serializers import AccountProfileSerializer

UserModel = get_user_model()
class ProductSerializer(serializers.ModelSerializer):
    name = serializers.CharField(validators=[UniqueValidator(queryset=ProductModel.objects.all(), message='Продукт з такою назвою вже існує.')])
    slug = serializers.CharField(validators=[UniqueValidator(queryset=ProductModel.objects.all(), message='Продукт з таким slug вже існує.')])
    class Meta:
        model = ProductModel
        fields = ('id', 'name', 'type', 'slug','description','price', 'currency', 'duration_days', )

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
