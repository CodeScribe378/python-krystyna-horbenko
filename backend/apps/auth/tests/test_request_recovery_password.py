from unittest import TestCase
from unittest.mock import MagicMock, patch

from django.contrib.auth import get_user_model

from rest_framework.test import APIRequestFactory

from apps.auth.views import RecoveryRequestPasswordAPIView

UserModel = get_user_model()

class TestRequestRecoveryPassword(TestCase):
    @patch('apps.auth.views.EmailService.change_password')
    @patch('apps.auth.views.EmailSerializer')
    @patch('apps.auth.views.get_object_or_404')
    def test_post(self,mock_get_object: MagicMock, mock_serializer_class: MagicMock, mock_email: MagicMock):
       fake_serializer = MagicMock()
       fake_serializer.data = {'email': 'test@gmail.com'}
       mock_serializer_class.return_value = fake_serializer
       fake_user = MagicMock()
       mock_get_object.return_value = fake_user
       factory = APIRequestFactory()
       request = factory.post(
           'auth/request_recovery/',
           {'email': 'test@gmail.com'},
           format='json'
       )
       response = RecoveryRequestPasswordAPIView.as_view()(request)

       mock_serializer_class.assert_called_once_with(
           data={'email': 'test@gmail.com'}
       )
       fake_serializer.is_valid.assert_called_once_with(raise_exception=True)
       mock_get_object.assert_called_once_with( UserModel,email='test@gmail.com')
       mock_email.assert_called_once_with( fake_user)
       self.assertEqual(response.status_code, 200)
       self.assertEqual(
           response.data,
           {
               'detail': 'Лист для оновлення паролю надіслано вам на пошту'
           }
       )



