
from django.urls import path

from apps.car.views import (
    CarBrandListCreateAPIView,
    CarBrandRetrieveUpdateDestroyAPIView,
    CarModelAddCarBrandAPIView,
    CarModelRetrieveUpdateDestroyAPIView,
    MissingModelMessageListCreateAPIView,
    MissingModelMessageRetrieveDeleteAPIView,
)

urlpatterns = [
    path('/brands', CarBrandListCreateAPIView.as_view(), name='list_create_car_brands'),
    path('/brands/<int:pk>', CarBrandRetrieveUpdateDestroyAPIView.as_view(), name='retrieve_update_destroy_car_brand'),
    path('/brands/<int:pk>/models', CarModelAddCarBrandAPIView.as_view(),name='add_model_to_brand'),
    path('/models/<int:pk>', CarModelRetrieveUpdateDestroyAPIView.as_view(),name='list_create_model'),
    path('/messages', MissingModelMessageListCreateAPIView.as_view(),name='list_create_messages_about_missing_model_brand'),
    path('/messages/<int:pk>', MissingModelMessageRetrieveDeleteAPIView.as_view(),name='retrieve_destroy_message'),


]
