from unittest import TestCase
from unittest.mock import MagicMock, patch

from apps.product.tasks.subscription_task import expire_subscriptions_task


class TestExpireSubscriptionsTask(TestCase):
    @patch('apps.product.tasks.subscription_task.SubscriptionService.expire_subscriptions')
    def test_celery_task_calls_service(self, mock_expire:MagicMock):
        expire_subscriptions_task()
        mock_expire.assert_called_once()
