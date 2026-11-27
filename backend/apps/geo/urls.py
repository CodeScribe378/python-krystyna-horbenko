from django.urls import path

from apps.geo.views import (
    CountryListCreateAPIView,
    CountryRetrieveUpdateDestroyAPIView,
    RegionAddToCountryAPIView,
    RegionRetrieveUpdateDestroyAPIView,
)

urlpatterns = [
    path('/countries', CountryListCreateAPIView.as_view(), name='list_create_countries'),
    path('/countries/<int:pk>', CountryRetrieveUpdateDestroyAPIView.as_view(), name='retrieve_update_destroy_country'),
    path('/countries/<int:pk>/regions', RegionAddToCountryAPIView.as_view(), name='add_region_to_country'),
    path('/regions/<int:pk>', RegionRetrieveUpdateDestroyAPIView.as_view(), name='retrieve_update_destroy_region'),
]