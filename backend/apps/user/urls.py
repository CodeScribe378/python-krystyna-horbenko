
from django.urls import path

from apps.user.views import (
    ActivateUserAPIView,
    DeactivateUserAPIView,
    UserListCreateAPIView,
    UserManagerListCreateAPIView,
    UserProfileUpdateAPIView,
    UserRetrieveAPIView,
)

urlpatterns = [
    path('', UserListCreateAPIView.as_view(), name='list_create_users'),
    path('/<int:pk>', UserRetrieveAPIView.as_view(), name='retrieve_user'),
    path('/<int:pk>/profile', UserProfileUpdateAPIView.as_view(), name='update_user_profile'),
    path('/managers', UserManagerListCreateAPIView.as_view(), name='list_create_managers'),
    path('/<int:pk>/deactivate', DeactivateUserAPIView.as_view(), name='deactivate_user'),
    path('/<int:pk>/activate', ActivateUserAPIView.as_view(), name='activate_user'),

]