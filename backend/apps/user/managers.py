
from django.contrib.auth.models import UserManager as Manager

from apps.user.choices import RoleChoice


class UserManager(Manager):

    def create_user(self,email=None,password=None, **extra_fields):
        if not email:
            raise ValueError('Користувач повинен мати email')
        if not password:
            raise ValueError('Користувач повинен мати пароль')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self,email=None,password=None,**extra_fields):
        from apps.user.models import ProfileModel

        extra_fields.setdefault('is_active',True)
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('global_role', RoleChoice.ADMIN)

        if extra_fields['is_active'] is not True:
            raise ValueError('Суперкористувач повинен мати is_active=True')
        if extra_fields['is_staff'] is not True:
            raise ValueError('Суперкористувач повинен мати is_staff=True')
        if extra_fields['is_superuser'] is not True:
            raise ValueError('Суперкористувач повинен мати is_superuser=True')
        if extra_fields['global_role'] != RoleChoice.ADMIN:
            raise ValueError('Суперкористувач повинен мати global_role=ADMIN')

        user = self.create_user(email, password, **extra_fields)
        ProfileModel.objects.create(
            user=user,
            name='Admin',
            surname='Admin',
            telephone='+380000000000'
        )
        return user

