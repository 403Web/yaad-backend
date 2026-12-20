from django.urls import path

from .views import HealthzAPIView, SofreAPIView, MySofreAPIView


app_name = 'core_api_v1'


urlpatterns = [
    path('healthz/', HealthzAPIView.as_view(), name='healthz'),
    path('sofre/<public_ref>/', SofreAPIView.as_view(), name='sofre'),
    path('my-sofre/', MySofreAPIView.as_view(), name='my_sofre')
]
