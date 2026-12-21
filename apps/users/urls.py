from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (RegisterView,
                    MeView,
                    ChangePasswordView,
                    LogoutView,
                    PasswordResetRequestView,
                    PasswordResetConfirmView,
                    EmailVerificationView,
                    EmailVerificationConfirmView)


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', MeView.as_view(), name='me'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('password-reset/', PasswordResetRequestView.as_view(), name='password_reset'),
    path('password-reset/confirm/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('email-verification/', EmailVerificationView.as_view(), name='email_verification'),
    path('email-verification/confirm/', EmailVerificationConfirmView.as_view(), name='email_verification_confirm'),
]