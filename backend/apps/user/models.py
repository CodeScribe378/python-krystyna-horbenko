
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.core import validators as V
from django.db import models

from core.enums.regex_enum import RegexEnum
from core.models import BaseModel

from apps.user.choices import AccountTypeChoice, RoleChoice
from apps.user.managers import UserManager


class UserModel(AbstractBaseUser, PermissionsMixin, BaseModel):
    class Meta:
        db_table = 'auth_user'
        ordering = ('-id',)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    global_role = models.CharField(choices=RoleChoice.choices, max_length=7, default=RoleChoice.BUYER)
    USERNAME_FIELD = 'email'
    objects = UserManager()

class ProfileModel(BaseModel):
    class Meta:
        db_table = 'profiles'
    name = models.CharField(max_length=20, validators=[V.RegexValidator(RegexEnum.NAME.pattern, RegexEnum.NAME.msg)])
    surname = models.CharField(max_length=20, validators=[V.RegexValidator(RegexEnum.SURNAME.pattern, RegexEnum.SURNAME.msg)])
    telephone = models.CharField(max_length=20, validators=[V.RegexValidator(RegexEnum.TELEPHONE.pattern, RegexEnum.TELEPHONE.msg)])
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, related_name='profile')

class AccountProfileModel(BaseModel):
    class Meta:
        db_table = 'account_profiles'
    account_type = models.CharField(max_length=7, choices=AccountTypeChoice.choices, default=AccountTypeChoice.BASE)
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, related_name='account_profile')






