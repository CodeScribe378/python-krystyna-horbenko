
from configs.celery import app
from core.services.currency_service import CurrencyService


@app.task
def update_currency_task():
    CurrencyService.update_listings_currency()