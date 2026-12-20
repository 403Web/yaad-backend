from django.urls import path

from .views import RequestCodeAPIView, VerifyCodeAPIView, DiscardTokenAPIView, TestAuthAPIView


app_name = 'accounts_api_v1'


urlpatterns = [
    path('request-code/', RequestCodeAPIView.as_view(), name='request-code'),
    path('verify-code/', VerifyCodeAPIView.as_view(), name='verify-code'),
    path('logout/', DiscardTokenAPIView.as_view(), name='logout'),

    path('test-auth/', TestAuthAPIView.as_view()),
]
