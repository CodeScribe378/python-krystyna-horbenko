
from django.urls import path

from apps.payment.views import (
    BuyProductAPIView,
    MyPaymentAPIView,
    PaymentConfirmAPIView,
    PaymentListAPIView,
    PaymentRetrieveAPIView,
)

urlpatterns = [

    path('', PaymentListAPIView.as_view(), name='list_payments'),
    path('/products/<int:pk>/buy', BuyProductAPIView.as_view(), name='buy_product'),
    path('/<int:pk>/confirm', PaymentConfirmAPIView.as_view(), name='confirm_payment'),
    path('/<int:pk>', PaymentRetrieveAPIView.as_view(), name='retrieve_payment'),
    path('/my_payments', MyPaymentAPIView.as_view(), name='list_my_payments'),

]