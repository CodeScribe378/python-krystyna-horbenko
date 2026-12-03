from rest_framework.exceptions import ValidationError

from core.services.email_service import EmailService
from core.services.profanity_service import contains_profanity

from apps.listing.choices import StatusChoice
from apps.listing.serializers import DescriptionSerializer


class ListingModerationService:
    @staticmethod
    def moderate_listing_after_create(listing):
        if contains_profanity(listing.description):
            listing.status = StatusChoice.PENDING
        else:
            listing.status = StatusChoice.ACTIVE
        listing.save(update_fields=['status'])
        return listing.status == StatusChoice.PENDING

    @staticmethod
    def moderate_listing_after_edit(listing):
        if not contains_profanity(listing.description):
            listing.status = StatusChoice.ACTIVE
            listing.edit_attempts = 0
            listing.save()
            return listing
        listing.edit_attempts += 1
        if listing.edit_attempts >= 3:
            listing.status = StatusChoice.INACTIVE
            listing.save()
            EmailService.send_email_to_manager.delay(listing.id)
            return listing
        listing.status = StatusChoice.PENDING
        listing.save()
        return listing

    @staticmethod
    def get_moderation_response(listing):
        if listing.status == StatusChoice.PENDING:
            return f"Ваше оголошення містить ненормативну лексику. Будь ласка, відредагуйте його. {listing.edit_attempts} спроб з 3 "
        elif listing.status == StatusChoice.INACTIVE:
            return "Ваше оголошення містить ненормативну лексику. Ваше оголошення відправлено менеджеру на перевірку."

        else:
            return "Оголошення оновлено успішно."


    @staticmethod
    def manager_update_description(listing, data):
        if listing.status != StatusChoice.INACTIVE:
            raise ValidationError({"detail":"Це оголошення не має неактивного статусу. Воно не підлягає корегуванню з боку менеджерів."})
        description = data.get("description")
        if contains_profanity(description):
            raise ValidationError({"detail": "Ваше оголошення містить ненормативну лексику"})

        serializer = DescriptionSerializer(instance=listing, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        listing.status = StatusChoice.ACTIVE
        listing.edit_attempts = 0
        listing.save()

        return listing

