from django.db import IntegrityError
from django.db.models import ProtectedError

from rest_framework import status
from rest_framework.generics import (
    GenericAPIView,
    ListCreateAPIView,
    RetrieveDestroyAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.response import Response

from core.pagination import PagePagination

from apps.car.models import CarBrandModel, CarModel, MissingCarMessageModel
from apps.car.serializers import CarBrandSerializer, CarModelSerializer, MissingCarMessageSerializer
from apps.user.permissions import AllowSafeMethods, CanManageMessageAboutMissingBrandOrModel, IsManagerUser, IsSuperUser


class CarBrandListCreateAPIView(ListCreateAPIView):
    queryset = CarBrandModel.objects.all()
    serializer_class = CarBrandSerializer
    permission_classes = [AllowSafeMethods| IsManagerUser | IsSuperUser]
    pagination_class = None

class CarBrandRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = CarBrandModel.objects.all()
    serializer_class = CarBrandSerializer
    permission_classes= [AllowSafeMethods|IsSuperUser|IsManagerUser]

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Неможливо видалити бренд, тому що він використовується в оголошеннях"},
                status=status.HTTP_409_CONFLICT
            )


class CarModelAddCarBrandAPIView(GenericAPIView):
    queryset = CarBrandModel.objects.all()
    permission_classes = [IsManagerUser | IsSuperUser]
    def post(self, *args, **kwargs):
        car_brand = self.get_object()
        data = self.request.data
        serializer = CarModelSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        try:
            serializer.save(brand=car_brand)
        except IntegrityError:
            return Response(
                {"detail": "Модель з такою назвою вже існує для цього бренду."},
                status=status.HTTP_400_BAD_REQUEST
            )
        serializer_car_brand = CarBrandSerializer(car_brand)
        return Response(serializer_car_brand.data, status=status.HTTP_201_CREATED)


class CarModelRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = CarModel.objects.all()
    serializer_class = CarModelSerializer
    http_method_names = ['get', 'patch', 'delete']
    permission_classes = [AllowSafeMethods|IsManagerUser | IsSuperUser]

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({"detail": "Неможливо видалити модель, тому що вона використовується в оголошеннях."},status=status.HTTP_409_CONFLICT)

class MissingModelMessageListCreateAPIView(GenericAPIView):
    permission_classes = (CanManageMessageAboutMissingBrandOrModel,)
    pagination_class = PagePagination
    def get(self, *args, **kwargs):
       cars = MissingCarMessageModel.objects.all()
       page = self.paginate_queryset(cars)
       if page is not None:
           serializer = MissingCarMessageSerializer(page, many=True)
           return self.get_paginated_response(serializer.data)
       serializer = MissingCarMessageSerializer(cars, many=True)
       return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, *args, **kwargs):
        user = self.request.user
        data = self.request.data
        serializer = MissingCarMessageSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        message =serializer.save(user=user)
        serializer_res = MissingCarMessageSerializer(instance =message)
        return Response(serializer_res.data, status=status.HTTP_201_CREATED)


class MissingModelMessageRetrieveDeleteAPIView(RetrieveDestroyAPIView):
    queryset = MissingCarMessageModel.objects.all()
    serializer_class = MissingCarMessageSerializer
    http_method_names = ['get', 'delete']
    permission_classes = [IsSuperUser | IsManagerUser]

