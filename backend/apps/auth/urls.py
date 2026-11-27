from django.urls import path

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.auth.views import RecoveryPasswordAPIView, RecoveryRequestPasswordAPIView

urlpatterns = [
    path('', TokenObtainPairView.as_view(), name='auth_login'),
    path('/refresh', TokenRefreshView.as_view(), name='auth_refresh'),
   path('/request_recovery', RecoveryRequestPasswordAPIView.as_view(), name='auth_recovery'),
    path('/recovery_password/<str:token>', RecoveryPasswordAPIView.as_view(), name='auth_recovery_password'),
]
