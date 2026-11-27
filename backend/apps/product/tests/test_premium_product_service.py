from unittest import TestCase
from unittest.mock import MagicMock

from apps.product.services.premium_product_service import PremiumProductService
from apps.user.choices import AccountTypeChoice


class TestPremiumProductService(TestCase):

    def test_deactivate(self):
        fake_user = MagicMock()
        fake_subscription = MagicMock()
        fake_subscription.user = fake_user
        fake_user.account_profile.account_type =  AccountTypeChoice.PREMIUM
        PremiumProductService.deactivate(
            fake_subscription
        )
        self.assertEqual(
            fake_user.account_profile.account_type,
            AccountTypeChoice.BASE
        )
        fake_user.account_profile.save.assert_called_once()
