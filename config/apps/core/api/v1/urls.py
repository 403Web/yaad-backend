from django.urls import path

from .views import (
    HealthzAPIView,
    ServerTimeAPIView,
    ServerTimeLocalNowAPIView,
    ServerTimeSalTahvilAPIView,
    SofreAPIView,
    MySofreAPIView
)


app_name = 'core_api_v1'


urlpatterns = [
    path('healthz/', HealthzAPIView.as_view(), name='healthz'),
    path('server-time/', ServerTimeAPIView.as_view(), name='server-time'),
    path(
        'server-time/local-now/',
        ServerTimeLocalNowAPIView.as_view(),
        name='server_time_local_now'
    ),
    path(
        'server-time/sal-tahvil/',
        ServerTimeSalTahvilAPIView.as_view(),
        name='server_time_sal_tahvil'
    ),
    path('sofre/<public_ref>/', SofreAPIView.as_view(), name='sofre'),
    path('my-sofre/', MySofreAPIView.as_view(), name='my_sofre')
]
