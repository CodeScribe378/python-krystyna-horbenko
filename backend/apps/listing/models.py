

from django.contrib.auth import get_user_model
from django.db import models

from core.choices.currency_choices import CurrencyChoice
from core.models import BaseModel
from core.services.file_service import upload_car_photo

from apps.car.models import CarBrandModel, CarModel
from apps.geo.models import CountryModel, RegionModel
from apps.listing.choices import StatusChoice

UserModel = get_user_model()


class ListingModel(BaseModel):
    class Meta:
        db_table = 'listings'
        ordering = ('-id',)
    brand = models.ForeignKey(CarBrandModel, on_delete=models.PROTECT, related_name='listings_car_brand')
    model = models.ForeignKey(CarModel, on_delete=models.PROTECT, related_name='listings_car_model')
    description = models.TextField()
    country = models.ForeignKey(CountryModel, on_delete=models.PROTECT, related_name='listings_country')
    region = models.ForeignKey(RegionModel, on_delete=models.PROTECT, related_name='listings_region')
    main_photo = models.ImageField(upload_to=upload_car_photo, blank=True)


    price_original = models.FloatField()
    currency_original = models.CharField(max_length=3, choices= CurrencyChoice.choices)

    price_in_usd = models.FloatField(null=True, blank=True)
    price_in_eur = models.FloatField(null=True, blank=True)
    price_in_uah = models.FloatField(null=True, blank=True)

    rate_usd = models.FloatField(null=True, blank=True)
    rate_eur = models.FloatField(null=True, blank=True)
    rate_uah = models.FloatField(null=True, blank=True)
    rate_date = models.DateField(null=True, blank=True)

    edit_attempts = models.IntegerField(default=0)
    status = models.CharField(max_length= 8, choices = StatusChoice.choices, default= StatusChoice.PENDING)

    user = models.ForeignKey(UserModel, on_delete=models.CASCADE, related_name='listings')


class ListingViewModel(models.Model):
    class Meta:
        db_table = 'views'
    listing = models.ForeignKey(ListingModel, on_delete=models.CASCADE, related_name='views')
    viewed_at = models.DateTimeField(auto_now_add=True)


class ListingPhotoCollectionModel(BaseModel):
    class Meta:
        db_table = 'listing_photos'
    photo = models.ImageField(upload_to = upload_car_photo)
    listing = models.ForeignKey(ListingModel, on_delete=models.CASCADE, related_name='collection_photos')


