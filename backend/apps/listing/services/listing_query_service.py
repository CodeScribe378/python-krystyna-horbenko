from apps.listing.choices import StatusChoice
from apps.listing.models import ListingModel
from apps.user.choices import RoleChoice


class ListingQueryService:
    @staticmethod
    def get_listings_for_users(user):
        if user.is_authenticated and user.global_role in [RoleChoice.MANAGER, RoleChoice.ADMIN]:
            return ListingModel.objects.all()
        return ListingModel.objects.filter(status=StatusChoice.ACTIVE, user__is_active = True)

