from unittest import TestCase
from unittest.mock import MagicMock, patch

from apps.listing.choices import StatusChoice
from apps.listing.services.listing_moderation_service import ListingModerationService


class TestModerateListingAfterEdit(TestCase):
    @patch('apps.listing.services.listing_moderation_service.EmailService.send_email_to_manager.delay')
    @patch('apps.listing.services.listing_moderation_service.contains_profanity')
    def test_listing_with_profanity_with_2_attempts(self, mock_profanity:MagicMock, mock_delay: MagicMock):
        fake_listing = MagicMock()
        fake_listing.id = 1
        fake_listing.status = StatusChoice.PENDING
        fake_listing.description = 'падло'
        fake_listing.edit_attempts = 2
        mock_profanity.return_value = True

        ListingModerationService.moderate_listing_after_edit(fake_listing)

        mock_profanity.assert_called_once_with(fake_listing.description)
        fake_listing.save.assert_called_once()
        mock_delay.assert_called_once_with(fake_listing.id)
        self.assertEqual(fake_listing.status, StatusChoice.INACTIVE)
        self.assertEqual(fake_listing.edit_attempts, 3)





