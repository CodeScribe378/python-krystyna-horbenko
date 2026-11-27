class PhotoCollectionService:
    MAX_PHOTOS = 5
    @classmethod
    def can_add_photo_to_listing(cls, listing):
        return listing.collection_photos.count()< cls.MAX_PHOTOS