from django.contrib.auth import get_user_model
from django.db.transaction import atomic

from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from apps.user.models import AccountProfileModel, ProfileModel

UserModel = get_user_model()


class AccountProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountProfileModel
        fields = ( 'account_type', )


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileModel
        fields = ('id', 'name', 'surname', 'telephone', )
        extra_kwargs = {
            "name": {
                'error_messages': {
                    'max_length': "Ім'я не може містити більше 20 символів."
                },
            },
            "surname": {
                "error_messages": {
                    'max_length': "Прізвище не може містити більше 20 символів."
                }
            },
            "telephone": {
                "error_messages": {
                    'max_length': "Телефон не може містити більше 20 символів."
                }
            }
        }


class UserSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(validators=[UniqueValidator(queryset=UserModel.objects.all(), message = 'Користувач з такою електронною адресою вже існує.')] )
    profile = ProfileSerializer()
    account_profile = AccountProfileSerializer(read_only=True)
    class Meta:
        model = UserModel
        fields = ('id',
                  'email',
                  'password',
                  'is_superuser',
                  'is_active',
                  'is_staff',
                  'global_role',
                  'created_at',
                  'updated_at',
                  'account_profile',
                  'profile',)
        read_only_fields = ('id',
                            'is_superuser',
                            'is_active',
                            'is_staff',
                            'global_role',
                            'created_at',
                            'updated_at',
                           )
        extra_kwargs = {
            'password': {'write_only': True}
        }

    @atomic
    def create(self, validated_data: dict):
        profile = validated_data.pop('profile')
        user = UserModel.objects.create_user(**validated_data)
        ProfileModel.objects.create(user=user, **profile)
        return user


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()
    class Meta:
        model = UserModel
        fields = ('profile',)

    def update(self, instance, validated_data:dict):
        profile_data = validated_data.get('profile', {})

        for key, value in profile_data.items():
            setattr(instance.profile, key, value)

        instance.profile.save()

        return instance





