
import os
from datetime import date
from unittest import TestCase
from unittest.mock import MagicMock, patch

from core.services.currency_service import CurrencyService

from apps.listing.choices import StatusChoice
from apps.listing.models import ListingModel


class TestCurrencyService(TestCase):
    @patch.dict(os.environ, {"USE_MOCK_SERVICES": "False"})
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

    @patch.dict(os.environ, {"USE_MOCK_SERVICES": "False"})
    @patch('core.services.currency_service.requests.get')
    def test_get_exchange_rates_exception(self, mock_get: MagicMock):
        mock_get.side_effect = Exception()
        result = CurrencyService.get_exchange_rates()
        self.assertIsNone(result)

    @patch('core.services.currency_service.get_object_or_404')
    def test_update_listing_currency(self, mock_get_object: MagicMock):
        currencies = {"USD": 40.0, "EUR": 42.0, "UAH": 1.0}

        fake_listing = MagicMock()
        fake_listing.id = 1
        fake_listing.currency_original = "USD"
        fake_listing.price_original = 100
        mock_get_object.return_value = fake_listing

        CurrencyService.update_listing_currency(fake_listing.id, currencies )

        self.assertEqual(fake_listing.rate_usd, 40.0)
        self.assertEqual(fake_listing.rate_eur, 42.0)
        self.assertEqual(fake_listing.rate_uah, 1.0)
        self.assertEqual(fake_listing.rate_date, date.today())

        self.assertEqual(fake_listing.price_in_usd, 100 * (40 / 40))
        self.assertEqual(fake_listing.price_in_eur, 100 * (40 / 42))
        self.assertEqual(fake_listing.price_in_uah, 100 * (40 / 1))

        fake_listing.save.assert_called_once()
        mock_get_object.assert_called_once_with(ListingModel,pk=fake_listing.id)

    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    @patch('core.services.currency_service.get_object_or_404')
    def test_update_listing_currency_gets_exchange_rates_when_currency_is_none(self, mock_get_object: MagicMock, mock_get_exchange_rates: MagicMock):
        currencies = {"USD": 40.0, "EUR": 42.0, "UAH": 1.0}
        mock_get_exchange_rates.return_value = currencies
        fake_listing = MagicMock()
        fake_listing.id = 1
        fake_listing.currency_original = "USD"
        fake_listing.price_original = 100
        mock_get_object.return_value = fake_listing

        CurrencyService.update_listing_currency(fake_listing.id)

        self.assertEqual(fake_listing.rate_usd, 40.0)
        self.assertEqual(fake_listing.rate_eur, 42.0)
        self.assertEqual(fake_listing.rate_uah, 1.0)
        self.assertEqual(fake_listing.rate_date, date.today())

        self.assertEqual(fake_listing.price_in_usd, 100 * (40 / 40))
        self.assertEqual(fake_listing.price_in_eur, 100 * (40 / 42))
        self.assertEqual(fake_listing.price_in_uah, 100 * (40 / 1))
        mock_get_exchange_rates.assert_called_once()
        mock_get_object.assert_called_once_with(
            ListingModel,
            pk=fake_listing.id
        )
        fake_listing.save.assert_called_once()

    @patch('core.services.currency_service.get_object_or_404')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    def test_update_listing_currency_when_rates_not_available(self, mock_get_rates:MagicMock, mock_get_object:MagicMock ):
        fake_listing = MagicMock()
        fake_listing.id = 1
        mock_get_object.return_value = fake_listing
        mock_get_rates.return_value = None
        CurrencyService.update_listing_currency(fake_listing.id)
        fake_listing.save.assert_not_called()
        mock_get_object.assert_called_once_with(ListingModel, pk=fake_listing.id)
        mock_get_rates.assert_called_once()


    @patch('core.services.currency_service.ListingModel.objects.filter')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    @patch('core.services.currency_service.CurrencyService.update_listing_currency')
    def test_update_listings_currency(self,mock_update_listing_currency:MagicMock, mock_get_rates:MagicMock,mock_filter:MagicMock):
        currencies = {"USD": 40.0,"EUR": 42.0,"UAH": 1.0}
        mock_get_rates.return_value = currencies
        fake_listing = MagicMock()
        fake_listing.status = StatusChoice.ACTIVE
        fake_listing.id = 1
        mock_filter.return_value = [fake_listing]
        CurrencyService.update_listings_currency()
        mock_get_rates.assert_called_once()
        mock_filter.assert_called_once_with(
            status=StatusChoice.ACTIVE
        )
        mock_update_listing_currency.assert_called_once_with(
            fake_listing.id,
            currencies
        )

    @patch('core.services.currency_service.ListingModel.objects.filter')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    def test_update_listings_currency_are_not_available(self, mock_get_rates:MagicMock, mock_filter_listings:MagicMock):
        mock_get_rates.return_value = None
        CurrencyService.update_listings_currency()
        mock_filter_listings.assert_not_called()
        mock_get_rates.assert_called_once()



    @patch('core.services.currency_service.get_object_or_404')
    @patch('core.services.currency_service.CurrencyService.get_exchange_rates')
    def test_update_listing_currency_missing_required_currency(
            self,
            mock_get_rates: MagicMock,
            mock_get_object: MagicMock
    ):
        mock_get_rates.return_value = {
            "USD": 40.0,
            "UAH": 1.0,
        }
        fake_listing = MagicMock()
        fake_listing.id = 1
        mock_get_object.return_value = fake_listing

        CurrencyService.update_listing_currency(fake_listing.id)
        mock_get_rates.assert_called_once()
        fake_listing.save.assert_not_called()
        mock_get_object.assert_called_once_with(ListingModel, pk=fake_listing.id)