from rest_framework import status
from rest_framework.response import Response

from apps.product.choices import ProductTypeChoices
from apps.product.serializers import SubscriptionSerializer


def build_response( result):
    if result and result.product.type == ProductTypeChoices.SUBSCRIPTION:
        return Response(
             SubscriptionSerializer(result).data, status=status.HTTP_201_CREATED
        )
    return Response({"detail": "Операція виконана успішно."}, status=status.HTTP_200_OK)


