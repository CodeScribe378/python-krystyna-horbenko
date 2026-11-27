from datetime import datetime, timedelta
from unittest import TestCase
from unittest.mock import MagicMock, patch

from apps.product.services.subscription_service import SubscriptionService


class TestSubscriptionServiceExpireSubscriptions(TestCase):
    @patch('apps.product.services.subscription_service.PRODUCT_HANDLERS')
    @patch('apps.product.services.subscription_service.SubscriptionModel.objects.filter')
    @patch('apps.product.services.subscription_service.now')
    def test_expire_subscriptions_premium(self, mock_now:MagicMock, mock_filter:MagicMock, mock_handler:MagicMock):

        fixed_now = datetime(2020, 1, 2)
        mock_now.return_value = fixed_now
        fake_subscription = MagicMock()
        fake_subscription.end_date = fixed_now - timedelta(days=1)
        fake_subscription.is_active = True
        fake_subscription.product.slug = 'premium'
        fake_handler = MagicMock()
        mock_handler.get.return_value = fake_handler

        mock_filter.return_value = [fake_subscription]


        SubscriptionService.expire_subscriptions()
        self.assertFalse(fake_subscription.is_active)
        mock_filter.assert_called_once_with(
            is_active=True,
            end_date__lt=fixed_now
        )
        fake_subscription.save.assert_called_once()
        mock_handler.get.assert_called_once_with('premium')
        fake_handler.deactivate.assert_called_once_with(fake_subscription)

    @patch('apps.product.services.subscription_service.PRODUCT_HANDLERS')
    @patch('apps.product.services.subscription_service.SubscriptionModel.objects.filter')
    @patch('apps.product.services.subscription_service.now')
    def test_expire_subscription_without_premium(self, mock_now:MagicMock, mock_filter:MagicMock, mock_handler:MagicMock):
        fixed_now = datetime(2020, 1, 2)
        mock_now.return_value = fixed_now

        fake_subscription = MagicMock()
        fake_subscription.end_date = fixed_now - timedelta(days=1)
        fake_subscription.is_active = True
        fake_subscription.product.slug = 'simple'

        mock_handler.get.return_value = None
        mock_filter.return_value = [fake_subscription]

        SubscriptionService.expire_subscriptions()

        self.assertFalse(fake_subscription.is_active)

        fake_subscription.save.assert_called_once()

        mock_handler.get.assert_called_once_with('simple')

