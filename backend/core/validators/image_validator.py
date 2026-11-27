from rest_framework import serializers

from PIL import Image

ALLOWED_IMAGE_TYPES = (
    "PNG",
    "JPEG",
    "WEBP",
)

def validate_image_format(image):
    img = Image.open(image)

    if img.format not in ALLOWED_IMAGE_TYPES:
        raise serializers.ValidationError(
            "Файли цього формату не підтримуються."
        )

    return image