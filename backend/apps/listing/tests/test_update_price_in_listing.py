from unittest import TestCase
from unittest.mock import MagicMock, patch

from rest_framework import status
from rest_framework.test import APIRequestFactory, force_authenticate

from apps.listing.views import ListingUpdateAPIView


class TestUpdatePriceInListing(TestCase):
    @patch('apps.listing.views.CurrencyService.update_listing_currency')
    @patch('apps.listing.views.ListingUpdateAPIView.get_object')
    @patch('apps.listing.views.ListingUpdateSerializer')
    def test_update_price(self,mock_serializer: MagicMock, mock_get_object: MagicMock, mock_currency_service: MagicMock ):
        fake_listing = MagicMock()
        fake_listing.id = 1
        mock_get_object.return_value = fake_listing

        fake_serializer = MagicMock()
        fake_serializer.save.return_value = fake_listing
        mock_serializer.return_value = fake_serializer

        fake_user = MagicMock()

        factory = APIRequestFactory()
        request = factory.patch('listings/1',
                               {"price_original": 50000},
                               format='json')
        force_authenticate(request, user=fake_user)
        response =  ListingUpdateAPIView.as_view()(request, pk=1)
        mock_get_object.assert_called_once()
        fake_serializer.is_valid.assert_called_once_with(raise_exception=True)
        fake_serializer.save.assert_called_once()
        mock_serializer.assert_called_once_with(
            instance=fake_listing,
            data={"price_original": 50000},
            partial=True
        )
        mock_currency_service.assert_called_once_with(fake_listing.id)
        fake_listing.refresh_from_db.assert_called_once()
        self.assertEqual(response.status_code, status.HTTP_200_OK)

