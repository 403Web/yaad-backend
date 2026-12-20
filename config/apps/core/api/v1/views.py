from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.utils import timezone
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth import get_user_model
from django.conf import settings

from ...models import Letter


"""
        NOTICE:
        All views must be re-written using serializers.
"""


User = get_user_model()


class HealthzAPIView(APIView):

    def get(self, request):
        return Response({'service': 'running', 'status': 'ok'})


class SofreAPIView(APIView):

    def get(self, request, public_ref):
        if request.user.is_authenticated and public_ref.upper() == request.user.public_ref:
            return redirect('core_api_v1:my_sofre')

        user = get_object_or_404(User, public_ref=public_ref.upper())
        relative_url = reverse_lazy(
            'core_api_v1:sofre',
            kwargs={'public_ref': public_ref}
        )

        response = {
            'server_time': timezone.localtime(),
            'sofre': {
                'name': user.name,
                'public_ref': user.public_ref,
                'url': {
                    'relative': relative_url,
                    'absolute': request.build_absolute_uri(relative_url)
                }
            },
            'letters': [
                {
                    'name': l.name,
                    'anonymous': l.anonymous,
                    'date': l.created_date
                } for l in user.letters.all()
            ]
        }

        return Response(response)

    def post(self, request, public_ref):
        user = get_object_or_404(User, public_ref=public_ref)
        data = request.data

        if not data.get('name'):

            if data.get('anonymous'):
                data['name'] = settings.ANONYMOUS_USER_NAME_FIELD

            else:
                return Response(
                    {'detail': 'name field is required.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        elif not data.get('content'):
            return Response(
                {'detail': 'content field is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        data['to_user'] = user
        Letter.objects.create(**data)

        return Response(
            {'detail': 'Your Letter instance has been created successfully.'},
            status=status.HTTP_201_CREATED
        )


class MySofreAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        server_time = timezone.localtime()
        relative_url = request.user.get_absolute_url()

        response = {
            'server_time': server_time,
            'sofre': {
                'name': request.user.name,
                'public_ref': request.user.public_ref,
                'url': {
                    'relative': relative_url,
                    'absolute': request.build_absolute_uri(relative_url)
                }
            },
            'letters': [
                {
                    'name': l.name,
                    'anonymous': l.anonymous,
                    'content': l.content if (
                        server_time > settings.SAL_TAHVIL_TIME
                    ) else 'hidden',
                    'date': l.created_date
                } for l in request.user.letters.all()
            ]
        }

        return Response(response)
