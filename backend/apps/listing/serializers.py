from django.contrib.auth import get_user_model

from rest_framework import serializers

from core.choices.currency_choices import CurrencyChoice
from core.validators.image_validator import validate_image_format

from apps.car.models import CarBrandModel, CarModel
from apps.car.serializers import CarModelSerializer
from apps.geo.models import CountryModel, RegionModel
from apps.geo.serializers import RegionSerializer
from apps.listing.models import ListingModel, ListingPhotoCollectionModel

UserModel = get_user_model()
class DescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListingModel
        fields = ('description',)

class ListingMainPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model =ListingModel
        fields = ('id','main_photo',)
    def validate_main_photo(self, main_photo):
        return validate_image_format(main_photo)


class PublicUserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='profile.name')
    surname = serializers.CharField(source='profile.surname')
    telephone = serializers.CharField(source='profile.telephone')
    class Meta:
        model = UserModel
        fields = ('name', 'surname', 'telephone',)



class PhotoCollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListingPhotoCollectionModel
        fields = ('id','photo',)

    def validate_photo(self, photo):
        return validate_image_format(photo)

class CountryListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CountryModel
        fields = ('id','name',)

class CarBrandListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarBrandModel
        fields = ('id','name',)

class ListingSerializer(serializers.ModelSerializer):

    collection_photos = PhotoCollectionSerializer(read_only=True, many=True)
    user = PublicUserSerializer(read_only=True)
    brand = CarBrandListingSerializer(read_only=True)
    brand_id = serializers.PrimaryKeyRelatedField(queryset=CarBrandModel.objects.all(), source='brand', write_only=True, error_messages={'does_not_exist': 'Бренд з таким ID не існує.'
    })
    model = CarModelSerializer(read_only=True)
    model_id = serializers.PrimaryKeyRelatedField(queryset=CarModel.objects.all(), source='model', write_only=True, error_messages={
        'does_not_exist': 'Модель з таким ID не існує.'
    })
    country= CountryListingSerializer(read_only=True)
    country_id = serializers.PrimaryKeyRelatedField(queryset=CountryModel.objects.all(), source='country', write_only=True, error_messages={
        'does_not_exist': 'Країни з таким ID не існує.'
    })
    region = RegionSerializer(read_only=True)
    region_id = serializers.PrimaryKeyRelatedField(queryset=RegionModel.objects.all(), source='region', write_only=True, error_messages={
        'does_not_exist': 'Регіон з таким ID не існує.'
    })
    currency_original = serializers.ChoiceField(
        choices=CurrencyChoice.choices,
        error_messages={
            'invalid_choice': 'Некоректне значення валюти. Доступні валюти: UAH, USD, EUR'
        }
    )

    class Meta:
        model = ListingModel
        fields = ('id',
                  'brand',
                  'brand_id',
                  'model',
                  'model_id',
                  'description',
                  'country',
                  'country_id',
                  'region',
                  'region_id',
                  'main_photo',
                  'price_original',
                  'currency_original',
                  'price_in_usd',
                  'price_in_eur',
                  'price_in_uah',
                  'rate_usd',
                  'rate_eur',
                  'rate_uah',
                  'rate_date',
                  'user',
                  'status',
                  'collection_photos',
                  )
        read_only_fields = (
                             'id',
                            'price_in_usd',
                            'price_in_eur',
                            'price_in_uah',
                            'rate_usd',
                            'rate_eur',
                            'rate_uah',
                            'rate_date',
                            'status',
                            )

    def validate(self, attrs):

        region = attrs['region']
        country = attrs['country']
        model = attrs['model']
        brand = attrs['brand']

        if region.country.id != country.id:
            raise serializers.ValidationError("Цього регіону в обраній країні не існує")
        if model.brand.id != brand.id:
            raise serializers.ValidationError("Цієї моделі не існує в обраній марці")
        return attrs

    def validate_price_original(self, price_original):
        if price_original <= 0:
            raise serializers.ValidationError("Ціна повинна бути більшою за 0.")
        return price_original

class ListingUpdateSerializer(serializers.ModelSerializer):
    user = PublicUserSerializer(read_only=True)
    brand = CarBrandListingSerializer(read_only=True)
    brand_id = serializers.PrimaryKeyRelatedField(queryset=CarBrandModel.objects.all(), source='brand', write_only=True, error_messages={ 'does_not_exist': 'Бренд з таким ID не існує.'})
    model = CarModelSerializer(read_only=True)
    model_id = serializers.PrimaryKeyRelatedField(queryset=CarModel.objects.all(), source='model', write_only=True, error_messages={ 'does_not_exist': 'Модель з таким ID не існує.'})
    country = CountryListingSerializer(read_only=True)
    country_id = serializers.PrimaryKeyRelatedField(queryset=CountryModel.objects.all(), source='country',write_only=True, error_messages={'does_not_exist': 'Країни з таким ID не існує.' })
    region = RegionSerializer(read_only=True)
    region_id = serializers.PrimaryKeyRelatedField(queryset=RegionModel.objects.all(), source='region', write_only=True, error_messages={'does_not_exist': 'Регіон з таким ID не існує.'})
    currency_original = serializers.ChoiceField(
        choices=CurrencyChoice.choices,
        error_messages={
            'invalid_choice': 'Некоректне значення валюти.'
        })

    class Meta:
        model = ListingModel
        fields = (
            'user',
            'brand',
            'brand_id',
            'model',
            'model_id',
            'country',
            'country_id',
            'region',
            'region_id',
            'price_original',
            'currency_original',)

    def validate(self, attrs):
        region = attrs.get('region') or getattr(self.instance, 'region', None)
        country = attrs.get('country') or getattr(self.instance, 'country', None)
        model = attrs.get('model') or getattr(self.instance, 'model', None)
        brand = attrs.get('brand') or getattr(self.instance, 'brand', None)

        if region and country and region.country.id != country.id:
            raise serializers.ValidationError("Цього регіону в обраній країні не існує")

        if brand and model and model.brand.id != brand.id:
            raise serializers.ValidationError("Обрана модель не належить обраній марці, або вказаний бренд не містить такої моделі.")

        return attrs
    def validate_price_original(self, price_original):
        if price_original <= 0:
            raise serializers.ValidationError("Ціна повинна бути більшою за 0.")
        return price_original





