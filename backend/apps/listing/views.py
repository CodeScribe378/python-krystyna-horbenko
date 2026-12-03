from django.core.exceptions import ObjectDoesNotExist

from rest_framework import status
from rest_framework.generics import GenericAPIView, ListAPIView, RetrieveDestroyAPIView, UpdateAPIView
from rest_framework.response import Response

from core.pagination import PagePagination
from core.services.currency_service import CurrencyService
from core.services.photo_service import PhotoCollectionService

from apps.listing.models import ListingModel, ListingViewModel
from apps.listing.serializers import (
    DescriptionSerializer,
    ListingMainPhotoSerializer,
    ListingSerializer,
    ListingUpdateSerializer,
    PhotoCollectionSerializer,
)
from apps.listing.services.listing_moderation_service import ListingModerationService
from apps.listing.services.listing_query_service import ListingQueryService
from apps.listing.services.listing_service import ListingService
from apps.listing.services.statistics_service import ListingStatsService
from apps.user.choices import RoleChoice
from apps.user.permissions import (
    CanEditDescription,
    CanRetrieveOrDeleteListing,
    CanViewOrCreateListing,
    IsManagerUser,
    IsOwnerAndListingActive,
    IsOwnerOnly,
    IsPremiumUser,
    IsSellerUser,
    IsSuperUser,
)


class ListingsListCreateAPIView(GenericAPIView):
    permission_classes = (CanViewOrCreateListing,)
    pagination_class = PagePagination
    def get_queryset(self):
        user = self.request.user
        return ListingQueryService.get_listings_for_users(user)
    def get(self, *args, **kwargs):
        listings = self.get_queryset()
        page = self.paginate_queryset(listings)
        if page is not None:
            serializer = ListingSerializer(
                page,
                many=True
            )
            return self.get_paginated_response(
                serializer.data
            )
        serializer = ListingSerializer(instance = listings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self,*args, **kwargs):
        user = self.request.user
        data = self.request.data
        ListingService.ensure_user_is_seller(user)
        ListingService.check_listing_limit(user)
        serializer = ListingSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        listing = serializer.save(user=user)

        CurrencyService.update_listing_currency(listing.id)
        listing.refresh_from_db()

        if ListingModerationService.moderate_listing_after_create(listing):
            return Response(
                {
                    "detail": "Ваше оголошення містить ненормативну лексику. Будь ласка, відредагуйте його. Маєте 3 спроби.",
                    "listing":  ListingSerializer(listing).data
                },
                status=status.HTTP_201_CREATED
            )

        response_serializer = ListingSerializer(listing)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

class ListingModifyDescriptionAPIView(GenericAPIView):
    queryset = ListingModel.objects.all()
    permission_classes = (CanEditDescription,)
    def patch(self,*args, **kwargs):
        listing_ = self.get_object()
        data = self.request.data

        serializer = DescriptionSerializer(instance = listing_, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        listing = serializer.save()

        listing_ = ListingModerationService.moderate_listing_after_edit(listing)
        message = ListingModerationService.get_moderation_response(listing_)
        return Response({
            "detail": message,
            "listing": ListingSerializer(listing_).data}, status= status.HTTP_200_OK)


class ListingRetrieveDeleteAPIView(RetrieveDestroyAPIView):
    queryset = ListingModel.objects.all()
    serializer_class = ListingSerializer
    http_method_names = ['get', 'delete']
    permission_classes = [CanRetrieveOrDeleteListing]

    def retrieve(self, request, *args, **kwargs):
        listing = self.get_object()
        if not (request.user.is_authenticated and (
                        request.user == listing.user
                        or request.user.global_role in [
                            RoleChoice.MANAGER,
                            RoleChoice.ADMIN,
                        ]

        )
        ):
            ListingViewModel.objects.create(listing=listing)
        response_serializer= self.get_serializer(listing)
        return Response(response_serializer.data, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        listing_ = self.get_object()
        if listing_.main_photo:
            listing_.main_photo.delete(save=False)
        for photo in listing_.collection_photos.all():
            photo.photo.delete(save=False)
        return super().destroy(request, *args, **kwargs)



class ListingAddPhotoAPIView(UpdateAPIView):
    serializer_class = ListingMainPhotoSerializer
    queryset = ListingModel.objects.all()
    http_method_names = ['put']
    permission_classes = (IsOwnerOnly,)

    def perform_update(self, serializer):
        listing = self.get_object()
        listing.main_photo.delete()
        super().perform_update(serializer)


class ListingAddCollectionPhotoAPIView(GenericAPIView):
    queryset = ListingModel.objects.all()
    permission_classes = (IsOwnerOnly,)
    def post(self, *args, **kwargs):
        listing = self.get_object()
        if not PhotoCollectionService.can_add_photo_to_listing(listing):
            return Response(
                {"detail": f"Максимальна кількість фото — {PhotoCollectionService.MAX_PHOTOS}"},
                status=status.HTTP_400_BAD_REQUEST
            )
        data = self.request.data
        serializer = PhotoCollectionSerializer(data=data, context={"request": self.request})
        serializer.is_valid(raise_exception=True)
        serializer.save(listing=listing)
        return Response(serializer.data, status=status.HTTP_201_CREATED)



class ListingDeleteCollectionPhotoAPIView(GenericAPIView):
    queryset = ListingModel.objects.all()
    permission_classes = (IsOwnerOnly,)
    def delete(self, *args, **kwargs):
        listing_collection= self.get_object()
        photo_pk = kwargs['photo_pk']
        try:
            photo = listing_collection.collection_photos.get(pk = photo_pk)
        except ObjectDoesNotExist:
            return Response({'detail': 'Фото не знайдено.'}, status=status.HTTP_404_NOT_FOUND)
        photo.photo.delete(save=False)
        photo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ListingUpdateAPIView(GenericAPIView):
    queryset = ListingModel.objects.all()
    permission_classes = (IsOwnerAndListingActive,)
    def patch(self,*args, **kwargs):
        listing = self.get_object()
        data = self.request.data
        serializer = ListingUpdateSerializer(instance=listing, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        listing = serializer.save()
        if 'price_original' in data:
            CurrencyService.update_listing_currency(listing.id)
            listing.refresh_from_db()
        response_final = ListingSerializer(listing)
        return Response(response_final.data, status=status.HTTP_200_OK)


class ManagerUpdateListingDescriptionAPIView(GenericAPIView):
    queryset = ListingModel.objects.all()
    serializer_class = DescriptionSerializer
    permission_classes = [IsManagerUser | IsSuperUser]

    def patch(self,*args, **kwargs):
        listing = self.get_object()
        data = self.request.data
        updated_listing = ListingModerationService.manager_update_description(listing, data)
        response_serializer = ListingSerializer(updated_listing)
        return Response(response_serializer.data, status=status.HTTP_200_OK)


class ListingStatsAPIView(GenericAPIView):
    queryset = ListingModel.objects.all()
    permission_classes = ((IsPremiumUser & IsOwnerOnly )| IsManagerUser | IsSuperUser,)

    def get(self, *args, **kwargs):
        listing = self.get_object()
        stats = ListingStatsService.get_statistics_about_listing(listing)
        return Response(stats, status = status.HTTP_200_OK)


class MyListingListAPIView(ListAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsSellerUser| IsSuperUser]
    def get_queryset(self):
        return ListingModel.objects.filter(user=self.request.user)







