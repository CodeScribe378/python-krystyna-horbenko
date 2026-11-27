from rest_framework.exceptions import ValidationError

from apps.user.choices import AccountTypeChoice, RoleChoice
from apps.user.models import AccountProfileModel


class ListingService:
    @staticmethod
    def ensure_user_is_seller(user):
        if user.global_role == RoleChoice.BUYER:
            user.global_role = RoleChoice.SELLER
            user.save()
        AccountProfileModel.objects.get_or_create(user=user)

    @staticmethod
    def check_listing_limit(user):
        if user.account_profile.account_type != AccountTypeChoice.BASE:
            return
        listings_count= user.listings.count()
        if listings_count >= 1:
            raise ValidationError(
                {"detail":'Ви не можете розміщувати більше ніж одне оголошення. Щоб розміщувати більше ніж одне повідомлення, придбайте пакет Premium.'})


