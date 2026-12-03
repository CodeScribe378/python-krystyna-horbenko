from django.db import IntegrityError
from django.db.models import ProtectedError

from rest_framework import status
from rest_framework.generics import GenericAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response

from apps.geo.models import CountryModel, RegionModel
from apps.geo.serializers import CountrySerializer, RegionSerializer
from apps.user.permissions import AllowSafeMethods, IsManagerUser, IsSuperUser


class CountryListCreateAPIView(ListCreateAPIView):
    queryset = CountryModel.objects.all()
    serializer_class = CountrySerializer
    permission_classes = [AllowSafeMethods|IsManagerUser | IsSuperUser]
    pagination_class = None

class CountryRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = CountryModel.objects.all()
    serializer_class = CountrySerializer
    http_method_names = ['get', 'patch', 'delete']
    permission_classes = [AllowSafeMethods|IsManagerUser | IsSuperUser]

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Неможливо видалити країну, оскільки вона використовується в оголошеннях."},
                status=status.HTTP_409_CONFLICT
            )

class RegionAddToCountryAPIView(GenericAPIView):
    queryset = CountryModel.objects.all()
    permission_classes = [AllowSafeMethods|IsManagerUser | IsSuperUser]
    def post(self,  *args, **kwargs):
        country = self.get_object()
        data = self.request.data
        serializer = RegionSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        try:
            serializer.save(country=country)
        except IntegrityError:
            return Response(
                {"detail": "Регіон з такою назвою вже існує в цій країні."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer_country = CountrySerializer(country)
        return Response(serializer_country.data, status=status.HTTP_201_CREATED)


class RegionRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = RegionModel.objects.all()
    serializer_class = RegionSerializer
    http_method_names = ['get', 'patch', 'delete']
    permission_classes = [AllowSafeMethods|IsManagerUser | IsSuperUser]

    def patch(self, request, *args, **kwargs):
        try:
            return super().patch(request, *args, **kwargs)
        except IntegrityError:
            return Response({"detail": "Регіон з такою назвою вже існує в цій країні."},
                status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({"detail": "Неможливо видалити регіон, оскільки він використовується в оголошеннях."}, status=status.HTTP_409_CONFLICT)