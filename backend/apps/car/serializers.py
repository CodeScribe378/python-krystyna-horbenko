

from django.contrib.auth import get_user_model

from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from rest_framework.validators import UniqueValidator

from apps.car.models import CarBrandModel, CarModel, MissingCarMessageModel

UserModel = get_user_model()

class CarModelSerializer(ModelSerializer):
    class Meta:
        model = CarModel
        fields = ('id', 'name')


class CarBrandSerializer(ModelSerializer):
    models = CarModelSerializer(many=True, read_only=True)
    name = serializers.CharField(
        validators=[
            UniqueValidator(
                queryset=CarBrandModel.objects.all(),
                message='Бренд автомобіля з такою назвою вже існує.'
            )
        ]
    )
    class Meta:
        model = CarBrandModel
        fields = ('id', 'name', 'models')

class UserMessageSerializer(ModelSerializer):
    name = serializers.CharField(source='profile.name')
    surname = serializers.CharField(source='profile.surname')
    class Meta:
        model = UserModel
        fields = ('id','name', 'surname')


class MissingCarMessageSerializer(ModelSerializer):
    user = UserMessageSerializer(read_only=True)
    class Meta:
        model = MissingCarMessageModel
        fields = ('id', 'user', 'brand', 'model', 'message', 'created_at', 'updated_at')

