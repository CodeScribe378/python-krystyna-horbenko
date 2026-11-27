from django.db.models import ProtectedError

from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response

from apps.product.models import ProductModel
from apps.product.serializers import ProductSerializer
from apps.user.permissions import AllowSafeMethods, IsManagerUser, IsSuperUser


class ProductListCreateAPIView(ListCreateAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowSafeMethods| IsManagerUser|IsSuperUser]

class ProductRetrieveUpdateDeleteAPIView(RetrieveUpdateDestroyAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializer
    http_method_names = ['get', 'patch', 'delete']
    permission_classes = [AllowSafeMethods|IsManagerUser | IsSuperUser]

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Неможливо видалити продукт, оскільки він використовується в платежах або підписках."},
                status=status.HTTP_409_CONFLICT
            )

