from django.urls import path

from apps.product.views import ProductListCreateAPIView, ProductRetrieveUpdateDeleteAPIView

urlpatterns = [
    path('', ProductListCreateAPIView.as_view(), name='list_create_products'),
    path('/<int:pk>', ProductRetrieveUpdateDeleteAPIView.as_view(), name='retrieve_update_destroy_product'),
]