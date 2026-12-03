from datetime import timedelta

from django.db.models import Avg
from django.utils.timezone import now

from rest_framework.exceptions import ValidationError

from apps.listing.choices import StatusChoice
from apps.listing.models import ListingModel


class ListingStatsService:
    @staticmethod
    def get_statistics_about_listing(listing):
        if listing.status != StatusChoice.ACTIVE:
            raise ValidationError(
                {"detail": "Статистика доступна лише для активних оголошень."}
            )
        now_ = now()
        today = now_.date()
        week_ago = now_ - timedelta(days=7)
        month_ago = now_ - timedelta(days=30)

        return {
            "total_views": listing.views.count(),
            "views_today": listing.views.filter(viewed_at__date=today).count(),
            "views_week": listing.views.filter(viewed_at__gte=week_ago).count(),
            "views_month": listing.views.filter(viewed_at__gte=month_ago).count(),
            "avg_price_region_in_uah": ListingModel.objects.filter(
                region=listing.region,
                brand=listing.brand,
                model=listing.model,
                status=StatusChoice.ACTIVE
            ).aggregate(avg=Avg('price_in_uah'))['avg'],
            "avg_price_region_in_usd": ListingModel.objects.filter(
                region=listing.region,
                brand= listing.brand,
                model=listing.model,
                status=StatusChoice.ACTIVE
            ).aggregate(avg=Avg('price_in_usd'))['avg'],
            "avg_price_region_in_eur": ListingModel.objects.filter(
                region=listing.region,
                brand=listing.brand,
                model=listing.model,
                status=StatusChoice.ACTIVE
            ).aggregate(avg=Avg('price_in_eur'))['avg'],
            "avg_price_country_in_uah": ListingModel.objects.filter(country=listing.country,
                                                                    brand=listing.brand,
                                                                    model=listing.model,
                                                                    status=StatusChoice.ACTIVE
            ).aggregate(avg=Avg('price_in_uah'))['avg'],
            "avg_price_country_in_eur": ListingModel.objects.filter(country=listing.country,
                                                                    brand=listing.brand,
                                                                    model=listing.model,
                                                                    status=StatusChoice.ACTIVE
                                                                    ).aggregate(avg=Avg('price_in_eur'))['avg'],
            "avg_price_country_in_usd": ListingModel.objects.filter(country=listing.country,
                                                                    brand=listing.brand,
                                                                    model=listing.model,
                                                                    status=StatusChoice.ACTIVE
                                                                    ).aggregate(avg=Avg('price_in_usd'))['avg']
        }
