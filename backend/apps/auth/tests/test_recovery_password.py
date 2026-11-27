from unittest import TestCase
from unittest.mock import MagicMock, patch

from rest_framework.test import APIRequestFactory

from core.services.jwt_service import ResetPasswordToken

from apps.auth.views import RecoveryPasswordAPIView


class TestRecoveryPassword(TestCase):
    @patch('apps.auth.views.JWTService.validate_token')
    @patch('apps.auth.views.PasswordSerializer')
    def test_post_recovery_password(self, mock_password_serializer_class: MagicMock, mock_validate_token: MagicMock):
        fake_user = MagicMock()
        mock_validate_token.return_value = fake_user
        fake_serializer = MagicMock()
        fake_serializer.data = {'password': 'test1password'}
        mock_password_serializer_class.return_value = fake_serializer
        factory = APIRequestFactory()
        request = factory.post(
            'auth/recovery_password/fake-token/',
            { 'password': 'test1password'},
            format='json'
        )
        response = RecoveryPasswordAPIView.as_view()(
            request, token='fake-token')
        mock_validate_token.assert_called_once_with(
            'fake-token',
            ResetPasswordToken )
        mock_password_serializer_class.assert_called_once_with(
            data={'password': 'test1password'})
        fake_serializer.is_valid.assert_called_once_with(raise_exception=True )
        fake_user.set_password.assert_called_once_with('test1password')
        fake_user.save.assert_called_once()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data,
            {
                'detail': 'Ваш пароль успішно змінено.'
            }
        )




