from rest_framework import serializers

from apps.geo.models import CountryModel, RegionModel


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegionModel
        fields = ('id','name', )

class CountrySerializer(serializers.ModelSerializer):
    regions = RegionSerializer(read_only=True, many=True)
    class Meta:
        model = CountryModel
        fields = ('id','name',  'regions')

