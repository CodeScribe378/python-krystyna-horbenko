from unittest import TestCase
from unittest.mock import MagicMock, call, patch

from core.services.email_service import EmailService
from core.services.jwt_service import ResetPasswordToken

from apps.user.choices import RoleChoice


class TestEmailService(TestCase):

    @patch('core.services.email_service.JWTService.create_token')
    @patch('core.services.email_service.EmailService._EmailService__send_email.delay')
    def test_change_password(self, mock_delay: MagicMock, mock_create_token: MagicMock):
        user = MagicMock()
        user.email = 'test@gmail.com'
        user.profile.name = 'User'
        mock_create_token.return_value = 'fake_token'
        EmailService.change_password(user)
        mock_create_token.assert_called_once_with(user, ResetPasswordToken)
        mock_delay.assert_called_once_with(to='test@gmail.com', template_name='password_change.html', context={'name': 'User', 'token': 'fake_token'}, subject='Змінити пароль')


    @patch('core.services.email_service.ListingModel.objects.get')
    @patch('core.services.email_service.UserModel.objects.filter')
    @patch('core.services.email_service.EmailService._EmailService__send_email.delay')
    def test_send_email_to_manager(self, mock_delay: MagicMock, mock_managers: MagicMock, mock_listing: MagicMock):
        fake_listing = MagicMock()
        fake_listing.id = 1
        fake_listing.user.profile.name = 'Name'
        fake_listing.user.profile.surname = 'Surname'
        fake_listing.description = 'падло'
        mock_listing.return_value = fake_listing

        fake_manager = MagicMock()
        fake_manager.email = 'management@gmail.com'
        fake_manager.global_role = RoleChoice.MANAGER

        fake_manager_second = MagicMock()
        fake_manager_second.email = 'management2@gmail.com'
        fake_manager_second.global_role = RoleChoice.MANAGER

        mock_managers.return_value = [fake_manager, fake_manager_second]

        EmailService.send_email_to_manager(fake_listing.id)
        mock_listing.assert_called_once_with(id=fake_listing.id)
        mock_managers.assert_called_once_with( global_role=RoleChoice.MANAGER)
        self.assertEqual(mock_delay.call_count, 2)

        mock_delay.assert_has_calls([call(to= 'management@gmail.com',  template_name='management_complaint.html', context={'name': fake_listing.user.profile.name, 'surname':fake_listing.user.profile.surname, 'id': fake_listing.id, 'text': fake_listing.description},  subject='Оголошення потребує ручної модерації'), call(to= 'management2@gmail.com',  template_name='management_complaint.html', context={'name': fake_listing.user.profile.name, 'surname':fake_listing.user.profile.surname, 'id': fake_listing.id, 'text': fake_listing.description},  subject='Оголошення потребує ручної модерації')])





