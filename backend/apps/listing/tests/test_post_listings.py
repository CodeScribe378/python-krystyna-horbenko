from unittest import TestCase
from unittest.mock import MagicMock, patch

from rest_framework import status
from rest_framework.test import APIRequestFactory, force_authenticate

from apps.listing.views import ListingsListCreateAPIView
from apps.user.choices import RoleChoice


class TestPostListingsForCurrencyService(TestCase):
    @patch('apps.listing.views.ListingModerationService.moderate_listing_after_create')
    @patch('apps.listing.views.CurrencyService.update_listing_currency')
    @patch('apps.listing.views.ListingSerializer')
    @patch('apps.listing.views.ListingService.ensure_user_is_seller')
    @patch('apps.listing.views.ListingService.check_listing_limit')
    def test_post(self, mock_limit:MagicMock, mock_ensure_seller: MagicMock, mock_serializer:MagicMock, mock_currency:MagicMock, mock_moderate: MagicMock   ):

        fake_user = MagicMock()
        fake_user.global_role = RoleChoice.SELLER


        fake_listing = MagicMock()
        fake_listing.id = 1
        fake_serializer = MagicMock()
        fake_serializer.save.return_value = fake_listing
        mock_serializer.return_value = fake_serializer

        mock_moderate.return_value = False

        factory = APIRequestFactory()
        request = factory.post('listings',
                               {"brand_id": 180001, "model_id": 210001,
                                "description": "Nisan Micra 2018 року випуску в хорошому технічному стані.",
                                "country_id": 270001, "region_id": 240001, "price_original": 1,
                                "currency_original": "UAH"},
                               format='json')
        force_authenticate(
            request,
            user=fake_user
        )
        response = ListingsListCreateAPIView.as_view()(request)

        mock_ensure_seller.assert_called_once_with(fake_user)
        mock_limit.assert_called_once_with(fake_user)
        fake_serializer.is_valid.assert_called_once_with(raise_exception=True)
        fake_serializer.save.assert_called_once_with(user=fake_user)
        mock_currency.assert_called_once_with(fake_listing.id)
        fake_listing.refresh_from_db.assert_called_once()
        mock_moderate.assert_called_once_with(fake_listing)

        fake_listing.refresh_from_db.assert_called_once()
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
