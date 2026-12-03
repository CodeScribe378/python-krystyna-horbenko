
from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.generics import GenericAPIView, ListCreateAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework.response import Response

from core.pagination import PagePagination

from apps.user.choices import RoleChoice
from apps.user.permissions import AllowCreateOrManagerList, CanManageUserStatus, IsManagerUser, IsOwnerUser, IsSuperUser
from apps.user.serializers import UserProfileUpdateSerializer, UserSerializer

UserModel = get_user_model()

class UserListCreateAPIView(ListCreateAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserSerializer
    permission_classes = (AllowCreateOrManagerList,)


class UserRetrieveAPIView(RetrieveAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserSerializer
    http_method_names = ['get']
    permission_classes = [IsOwnerUser|IsSuperUser|IsManagerUser]

class UserProfileUpdateAPIView(UpdateAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserProfileUpdateSerializer
    http_method_names = ['patch']
    permission_classes = (IsOwnerUser,)

class UserManagerListCreateAPIView(GenericAPIView):
    permission_classes = (IsSuperUser,)
    pagination_class = PagePagination

    def get(self, *args, **kwargs):
        managers = UserModel.objects.filter(global_role=RoleChoice.MANAGER)
        page = self.paginate_queryset(managers)
        if page is not None:
            serializer = UserSerializer(
                page,
                many=True
            )
            return self.get_paginated_response(
                serializer.data
            )
        serializer = UserSerializer(instance=managers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, *args, **kwargs):
        data = self.request.data
        serializer = UserSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save(global_role = RoleChoice.MANAGER)
        serializer_res = UserSerializer(user)
        return Response(serializer_res.data, status=status.HTTP_201_CREATED)

class DeactivateUserAPIView(GenericAPIView):
    queryset = UserModel.objects.all()
    permission_classes = [CanManageUserStatus]
    def post(self, request, *args, **kwargs):
        target_user = self.get_object()
        self.check_object_permissions(request, target_user)
        if not target_user.is_active:
            return Response(
                {"detail": "Користувач вже деактивований."},
                status=status.HTTP_400_BAD_REQUEST
            )
        target_user.is_active = False
        target_user.save()
        return Response({"detail": "Користувача деактивовано."}, status=status.HTTP_200_OK )

class ActivateUserAPIView(GenericAPIView):
    queryset = UserModel.objects.all()
    permission_classes = [CanManageUserStatus]

    def post(self, request, *args, **kwargs):
        target_user = self.get_object()
        self.check_object_permissions(request, target_user)
        if target_user.is_active:
            return Response(
                {"detail": "Користувач вже активований."},
                status=status.HTTP_400_BAD_REQUEST
            )
        target_user.is_active = True
        target_user.save()
        return Response({"detail": "Користувач активований."}, status=status.HTTP_200_OK )

