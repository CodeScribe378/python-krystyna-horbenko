from rest_framework.exceptions import ValidationError

from apps.user.choices import AccountTypeChoice


class PremiumProductService:
    @staticmethod
    def check_access(user):
        if user.account_profile.account_type != AccountTypeChoice.BASE:
            raise ValidationError(
                {"detail": "Premium доступний тільки для BASE акаунтів."}
            )
    @staticmethod
    def activate(user):
        user.account_profile.account_type = AccountTypeChoice.PREMIUM
        user.account_profile.save()

    @staticmethod
    def deactivate(subscription):
            user = subscription.user
            user.account_profile.account_type = AccountTypeChoice.BASE
            user.account_profile.save()


