from django.db import models

from core.models import BaseModel

from apps.geo.models import CountryModel, RegionModel
from apps.user.models import UserModel


class DealershipModel(BaseModel):
    class Meta:
        db_table = 'dealerships'
    name = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=20, blank=True)
    country = models.ForeignKey(CountryModel, on_delete=models.PROTECT, related_name='dealerships_country')
    region = models.ForeignKey(RegionModel, on_delete=models.PROTECT, related_name='dealerships_region')
    owner = models.ForeignKey(UserModel, on_delete=models.PROTECT,related_name='owned_dealerships')

class DealershipRoleModel(BaseModel):
    class Meta:
        db_table = 'dealership_roles'
    name = models.CharField(max_length=20)
    dealership = models.ForeignKey(DealershipModel,on_delete=models.CASCADE,related_name='roles')

class DealershipMemberModel(BaseModel):
    class Meta:
        db_table = 'dealership_members'
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE,related_name='dealership_memberships')
    dealership = models.ForeignKey(DealershipModel, on_delete=models.CASCADE,related_name='members' )
    role = models.ForeignKey(DealershipRoleModel,on_delete=models.PROTECT,related_name='role_members')

