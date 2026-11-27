from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.generics import GenericAPIView, get_object_or_404
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from core.services.email_service import EmailService
from core.services.jwt_service import JWTService, ResetPasswordToken

from apps.auth.serializers import EmailSerializer, PasswordSerializer

UserModel = get_user_model()


class RecoveryRequestPasswordAPIView(GenericAPIView):
    permission_classes = (AllowAny,)
    def post(self, *args, **kwargs):
        data= self.request.data
        serializer = EmailSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        user = get_object_or_404(UserModel, email=serializer.data['email'])
        EmailService.change_password(user)
        return Response({'detail':'Лист для оновлення паролю надіслано вам на пошту' }, status=status.HTTP_200_OK)


class RecoveryPasswordAPIView(GenericAPIView):
    permission_classes = (AllowAny,)
    def post(self, *args, **kwargs):
        token = kwargs['token']
        user = JWTService.validate_token(token, ResetPasswordToken)
        data = self.request.data
        serializer = PasswordSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        user.set_password(serializer.data['password'])
        user.save()
        return Response({'detail':'Ваш пароль успішно змінено.' }, status=status.HTTP_200_OK)

