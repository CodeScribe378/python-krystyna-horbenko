

from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.generics import GenericAPIView, ListAPIView, RetrieveAPIView, get_object_or_404
from rest_framework.response import Response

from core.exceptions.payment_status_exception import PaymentStatusException

from apps.payment.models import PaymentModel
from apps.payment.serializers import PaymentSerializer, PersonalPaymentSerializer
from apps.payment.services.build_response_service import build_response
from apps.payment.services.payment_confirm_service import PaymentConfirmService
from apps.product.models import ProductModel
from apps.product.services.product_service import ProductService
from apps.user.permissions import IsManagerUser, IsOwnerOnly, IsSellerUser, IsSuperUser

UserModel = get_user_model()

class BuyProductAPIView(GenericAPIView):
    permission_classes = [IsSellerUser|IsSuperUser]

    def post(self,  *args, **kwargs):
        user = self.request.user
        product_id= kwargs['pk']
        product = get_object_or_404(ProductModel, pk=product_id)
        ProductService.check_access(user, product)
        payment = PaymentModel.objects.create(
            product=product,
            amount=product.price,
            currency=product.currency,
            user=user,
        )
        serializer = PersonalPaymentSerializer(payment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class PaymentConfirmAPIView(GenericAPIView):
    queryset = PaymentModel.objects.all()
    permission_classes = (IsOwnerOnly,)

    def post(self, *args, **kwargs):
        user = self.request.user
        payment = self.get_object()

        try:
            result = PaymentConfirmService.confirm_payment(user, payment)
        except PaymentStatusException:
            return Response({"detail": "Неможливо підтвердити цей платіж."},
                            status=status.HTTP_400_BAD_REQUEST)

        return build_response(result)


class PaymentListAPIView(ListAPIView):
    queryset = PaymentModel.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsSuperUser | IsManagerUser]


class PaymentRetrieveAPIView(RetrieveAPIView):
    queryset = PaymentModel.objects.all()
    serializer_class = PaymentSerializer
    http_method_names = ['get']
    permission_classes = [IsSuperUser | IsManagerUser]


class MyPaymentAPIView(ListAPIView):
    serializer_class = PersonalPaymentSerializer
    permission_classes = [IsSellerUser| IsSuperUser]

    def get_queryset(self):
        return PaymentModel.objects.filter(user=self.request.user)










