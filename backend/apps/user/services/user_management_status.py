from django.db.transaction import atomic

from apps.listing.choices import StatusChoice
from apps.listing.models import ListingModel
from apps.user.choices import RoleChoice


class UserManagementStatusService:
    @staticmethod
    @atomic
    def deactivate_user(target_user):
        if target_user.global_role == RoleChoice.SELLER:
            ListingModel.objects.filter(
                user=target_user,
                status=StatusChoice.ACTIVE
            ).update(
                status=StatusChoice.INACTIVE
            )
        target_user.is_active = False
        target_user.save()