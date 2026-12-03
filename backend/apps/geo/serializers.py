from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from apps.geo.models import CountryModel, RegionModel


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegionModel
        fields = ('id','name', )
        extra_kwargs = {
            'name': {
                'validators': [UniqueValidator(queryset=RegionModel.objects.all(), message='Регіон із такою назвою вже існує.')],
                'error_messages': {
                    'max_length': 'Назва регіону повинна містити не більше 50 символів.',
                }
            }
        }

class CountrySerializer(serializers.ModelSerializer):
    regions = RegionSerializer(read_only=True, many=True)
    class Meta:
        model = CountryModel
        fields = ('id','name',  'regions')
        extra_kwargs = {
            'name':{
                'validators': [UniqueValidator(queryset=CountryModel.objects.all(), message='Країна із такою назвою вже існує.')],
                'error_messages': {
                    'max_length': 'Назва країни повинна містити не більше 50 символів.',
                }
            }
        }

