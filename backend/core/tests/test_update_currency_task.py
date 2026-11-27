from unittest import TestCase
from unittest.mock import MagicMock, patch

from core.tasks.update_currency_task import update_currency_task


class TestUpdateCurrencyTask(TestCase):
   @patch('core.tasks.update_currency_task.CurrencyService.update_listings_currency')
   def test_celery_calls_update_currency_task(self, mock_update: MagicMock):
       update_currency_task()
       mock_update.assert_called_once()
