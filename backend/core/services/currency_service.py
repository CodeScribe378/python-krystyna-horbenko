import os
from datetime import date

from rest_framework.generics import get_object_or_404

import requests

from apps.listing.choices import StatusChoice
from apps.listing.models import ListingModel


class CurrencyService:

    @staticmethod
    def get_exchange_rates():
        if os.environ.get('USE_MOCK_SERVICES', 'False') == 'True':
            return{
                'UAH': 1.0,
                'USD': 41.5,
                'EUR': 44.5,
            }

        url = "https://api.privatbank.ua/p24api/pubinfo?exchange&coursid=5"
        try:
            response = requests.get(url, timeout=5)
            data = response.json()
        except Exception:
            return None
        rates = {"UAH": 1.0}
        for item in data:
            if item["ccy"] == "USD":
                rates["USD"] = float(item["sale"])
            elif item["ccy"] == "EUR":
                rates["EUR"] = float(item["sale"])
        return rates

    @staticmethod
    def update_listing_currency(listing_id, currencies= None):
        listing = get_object_or_404(ListingModel, pk=listing_id)

        if currencies is None:
            currencies = CurrencyService.get_exchange_rates()
        if not currencies:
            return
        currency_usd = currencies.get('USD')
        currency_eur = currencies.get('EUR')
        currency_uah = currencies.get('UAH')
        if not currency_usd or not currency_eur or not currency_uah:
            return
        listing.rate_usd = currency_usd
        listing.rate_eur = currency_eur
        listing.rate_uah = currency_uah
        listing.rate_date = date.today()

        rate_original = currencies.get(listing.currency_original)

        listing.price_in_usd = listing.price_original * (rate_original / currency_usd)
        listing.price_in_eur = listing.price_original * (rate_original / currency_eur)
        listing.price_in_uah = listing.price_original * (rate_original / currency_uah)

        listing.save()


    @staticmethod
    def update_listings_currency():
        currencies = CurrencyService.get_exchange_rates()
        if not currencies:
            return
        listings = ListingModel.objects.filter(status=StatusChoice.ACTIVE)
        for listing in listings:
            CurrencyService.update_listing_currency(listing.id, currencies)


