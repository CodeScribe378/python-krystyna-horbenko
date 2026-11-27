from django.urls import path

from apps.listing.views import (
    ListingAddCollectionPhotoAPIView,
    ListingAddPhotoAPIView,
    ListingDeleteCollectionPhotoAPIView,
    ListingModifyDescriptionAPIView,
    ListingRetrieveDeleteAPIView,
    ListingsListCreateAPIView,
    ListingStatsAPIView,
    ListingUpdateAPIView,
    ManagerUpdateListingDescriptionAPIView,
    MyListingListAPIView,
)

urlpatterns = [

    path('', ListingsListCreateAPIView.as_view(), name='list_create_listings'),
    path('/<int:pk>/main_photo', ListingAddPhotoAPIView.as_view(), name='add_main_photo_listing'),
    path('/<int:pk>/collection_photos', ListingAddCollectionPhotoAPIView.as_view(), name='add_photos_listing'),
    path('/<int:pk>/collection_photos/<int:photo_pk>', ListingDeleteCollectionPhotoAPIView.as_view(), name='delete_photo_listing'),
    path('/<int:pk>/update', ListingUpdateAPIView.as_view(), name='update_listing'),
    path('/<int:pk>/description', ListingModifyDescriptionAPIView.as_view(), name='update_listing_description'),

    path('/<int:pk>', ListingRetrieveDeleteAPIView.as_view(), name='retrieve_delete_listing'),
    path('/<int:pk>/moderation/description', ManagerUpdateListingDescriptionAPIView.as_view(),
         name='manager_edit_description'),

    path('/<int:pk>/stats', ListingStatsAPIView.as_view(), name='get_listing_stats'),
    path('/my', MyListingListAPIView.as_view(), name='get_my_listing'),



]