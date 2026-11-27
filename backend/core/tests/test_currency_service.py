
from datetime import date
from unittest import TestCase
from unittest.mock import MagicMock, patch

from core.services.currency_service import CurrencyService

from apps.listing.choices import StatusChoice


class TestCurrencyService(TestCase):

    @patch('core.services.currency_service.requests.get')
    def test_get_exchange_rates(self, mock_get: MagicMock):
        mock_get.return_value.json.return_value = [
            {
                "ccy": "USD",
                "sale": "40.0"
            },
            {
                "ccy": "EUR",
                "sale": "42.0"
            }
        ]
        result = CurrencyService.get_exchange_rates()
        self.assertEqual(
            result,
            {
                "UAH": 1.0,
                "USD": 40.0,
                "EUR": 42.0
            }
        )
    @patch('core.services.currency_service.requests.get')
    def test_get_exchange_rates_exception(self, mock_get: MagicMock):
        mock_get.side_effect = Exception()
        result = CurrencyService.get_exchange_rates()
        self.assertIsNone(result)


    @patch('core.services.currency_service.ListingModel.objects.filter')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    def test_update_listings_currency(self, mock_get_rates:MagicMock, mock_filter:MagicMock):
        mock_get_rates.return_value = {"USD": 40.0, "EUR": 42.0, "UAH": 1.0}

        fake_listing = MagicMock()
        fake_listing.currency_original = "USD"
        fake_listing.price_original = 100
        fake_listing.statusChoice = StatusChoice.ACTIVE
        mock_filter.return_value = [fake_listing]

        CurrencyService.update_listings_currency()
        mock_filter.assert_called_once_with(status=StatusChoice.ACTIVE)
        self.assertEqual(fake_listing.rate_usd, 40.0)
        self.assertEqual(fake_listing.rate_eur, 42.0)
        self.assertEqual(fake_listing.rate_uah, 1.0)
        self.assertEqual(fake_listing.rate_date, date.today())

        self.assertEqual(fake_listing.price_in_usd, 100 * (40 / 40))
        self.assertEqual(fake_listing.price_in_eur, 100 * (40 / 42))
        self.assertEqual(fake_listing.price_in_uah, 100 * (40 / 1))

        fake_listing.save.assert_called_once()


    @patch('core.services.currency_service.ListingModel.objects.filter')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    def test_update_listings_currency_when_rates_not_available(self, mock_get_rates:MagicMock, mock_filter_listings:MagicMock ):
        mock_get_rates.return_value = None
        CurrencyService.update_listings_currency()
        mock_filter_listings.assert_not_called()


    @patch('core.services.currency_service.ListingModel.objects.filter')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    def test_update_listings_currency_missing_required_currency(
            self,
            mock_get_rates: MagicMock,
            mock_filter_listings: MagicMock
    ):
        mock_get_rates.return_value = {
            "USD": 40.0,
            "UAH": 1.0,
        }

        CurrencyService.update_listings_currency()
        mock_filter_listings.assert_not_called()