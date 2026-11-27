from datetime import date

import requests

from apps.listing.choices import StatusChoice
from apps.listing.models import ListingModel


class CurrencyService:

    @staticmethod
    def get_exchange_rates():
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
    def update_listings_currency():
        currencies = CurrencyService.get_exchange_rates()
        if not currencies:
            return
        currency_usd = currencies.get('USD')
        currency_eur = currencies.get('EUR')
        currency_uah = currencies.get('UAH')
        if not currency_usd or not currency_eur or not currency_uah:
            return
        listings = ListingModel.objects.filter(status=StatusChoice.ACTIVE)
        for item in listings:
            item.rate_usd = currency_usd
            item.rate_eur = currency_eur
            item.rate_uah = currency_uah
            item.rate_date = date.today()

            rate_original = currencies.get(item.currency_original)

            item.price_in_usd = item.price_original * (rate_original / currency_usd)
            item.price_in_eur = item.price_original * (rate_original / currency_eur)
            item.price_in_uah = item.price_original * (rate_original / currency_uah)

            item.save()


