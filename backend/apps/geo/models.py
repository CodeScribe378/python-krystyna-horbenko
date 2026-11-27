from django.core import validators as V
from django.db import models

from core.enums.regex_enum import RegexEnum
from core.models import BaseModel


class CountryModel(BaseModel):
    class Meta:
        db_table = 'countries'
    name = models.CharField(max_length=50, unique=True, validators=[V.RegexValidator(RegexEnum.NAME_COUNTRY.pattern, RegexEnum.NAME_COUNTRY.msg)])


class RegionModel(BaseModel):
    class Meta:
        db_table = 'regions'
        unique_together = ('country', 'name')
    name = models.CharField(max_length=50,  validators=[V.RegexValidator(RegexEnum.NAME_REGION.pattern, RegexEnum.NAME_REGION.msg)])
    country = models.ForeignKey(CountryModel, on_delete=models.CASCADE, related_name='regions')


