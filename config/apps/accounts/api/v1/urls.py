from django.urls import path

from .views import (
    RegisterAPIView,
    SignInAPIView,
    VerifyCodeAPIView,
    DiscardTokenAPIView,
    DestroyExpiredOTPAPIView,
    ChangeNameAPIView,
    DeleteAccountAPIView
)


app_name = 'accounts_api_v1'


urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('signin/', SignInAPIView.as_view(), name='signin'),
    path('verify-code/', VerifyCodeAPIView.as_view(), name='verify-code'),
    path('signout/', DiscardTokenAPIView.as_view(), name='signout'),
    path('destroy-otps/', DestroyExpiredOTPAPIView.as_view(), name='destroy_otps'),
    path('change-name/', ChangeNameAPIView.as_view(), name='change_name'),
    path('delete-account/', DeleteAccountAPIView.as_view(), name='delete_account')
]
