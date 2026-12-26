from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.utils import timezone
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth import get_user_model
from django.conf import settings
from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import serializers
from django_ratelimit.decorators import ratelimit
from django.utils.decorators import method_decorator

from ...models import Letter


"""
        NOTICE:
        All views must be re-written using serializers.
"""


User = get_user_model()
SAL_TAHVIL_TIME = settings.CONFIG('SAL_TAHVIL_TIME')


class HealthzAPIView(APIView):

    @extend_schema(
        responses={
            200: {
                'type': 'object',
                'properties': {
                    'service': {'type': 'string'},
                    'status': {'type': 'string'},
                }
            }
        }
    )
    def get(self, request):
        return Response({'service': 'running', 'status': 'ok'})


class ServerTimeAPIView(APIView):

    @extend_schema(
        responses={
            200: inline_serializer(
                name='ServerTimeResponse',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'server_time': serializers.DateTimeField(),
                    'sal_tahvil_time': serializers.DateTimeField()
                }
            )
        }
    )
    def get(self, request):
        return Response(
            {
                'auth': {
                    'status': (authenticated := request.user.is_authenticated),
                    'user': {
                        'id': request.user.id,
                        'public_ref': request.user.public_ref,
                        'email': request.user.email,
                        'name': request.user.name
                    } if authenticated else 'Anonymous'
                },
                'server_time': timezone.localtime(),
                'sal_tahvil_time': SAL_TAHVIL_TIME
            }
        )


class ServerTimeLocalNowAPIView(APIView):

    @extend_schema(
        responses={
            200: inline_serializer(
                name='ServerTimeResponse',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'server_time': serializers.DateTimeField()
                }
            )
        }
    )
    def get(self, request):
        return Response(
            {
                'auth': {
                    'status': (authenticated := request.user.is_authenticated),
                    'user': {
                        'id': request.user.id,
                        'public_ref': request.user.public_ref,
                        'email': request.user.email,
                        'name': request.user.name
                    } if authenticated else 'Anonymous'
                },
                'server_time': timezone.localtime()
            }
        )


class ServerTimeSalTahvilAPIView(APIView):

    @extend_schema(
        responses={
            200: inline_serializer(
                name='ServerTimeResponse',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'sal_tahvil_time': serializers.DateTimeField()
                }
            )
        }
    )
    def get(self, request):
        return Response(
            {
                'auth': {
                    'status': (authenticated := request.user.is_authenticated),
                    'user': {
                        'id': request.user.id,
                        'public_ref': request.user.public_ref,
                        'email': request.user.email,
                        'name': request.user.name
                    } if authenticated else 'Anonymous'
                },
                'sal_tahvil_time': SAL_TAHVIL_TIME
            }
        )


class SofreAPIView(APIView):

    @extend_schema(
        responses={
            200: inline_serializer(
                name='SofreResponse',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'server_time': serializers.DateTimeField(),
                    'sal_tahvil_time': serializers.DateTimeField(),
                    'sofre': inline_serializer(
                        name='SofreInfo',
                        fields={
                            'name': serializers.CharField(),
                            'public_ref': serializers.CharField(),
                            'url': inline_serializer(
                                name='SofreURL',
                                fields={
                                    'relative': serializers.CharField(),
                                    'absolute': serializers.URLField(),
                                }
                            ),
                        }
                    ),
                    'letters': inline_serializer(
                        name='SofreLetter',
                        fields={
                            'name': serializers.CharField(),
                            'anonymous': serializers.BooleanField(),
                            'date': serializers.DateTimeField(),
                        },
                        many=True,
                    ),
                }
            ),
            302: None,
            404: None,
        }
    )
    def get(self, request, public_ref):
        if request.user.is_authenticated and public_ref.upper() == request.user.public_ref:
            return redirect('core_api_v1:my_sofre')

        user = get_object_or_404(User, public_ref=public_ref.upper())
        relative_url = reverse_lazy(
            'core_api_v1:sofre',
            kwargs={'public_ref': public_ref}
        )

        response = {
            'auth': {
                'status': (authenticated := request.user.is_authenticated),
                'user': {
                    'id': request.user.id,
                    'public_ref': request.user.public_ref,
                    'email': request.user.email,
                    'name': request.user.name
                } if authenticated else 'Anonymous'
            },
            'server_time': timezone.localtime(),
            'sal_tahvil_time': SAL_TAHVIL_TIME,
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

    @extend_schema(
        request=inline_serializer(
            name='SofreCreateRequest',
            fields={
                'auth': inline_serializer(
                    name='AuthInfo',
                    fields={
                        'status': serializers.BooleanField(),
                        'user': inline_serializer(
                            name='AuthUser',
                            fields={
                                'id': serializers.IntegerField(),
                                'public_ref': serializers.CharField(),
                                'email': serializers.EmailField(),
                                'name': serializers.CharField()
                            }
                        )
                    }
                ),
                'name': serializers.CharField(
                    required=False,
                    allow_blank=True
                ),
                'content': serializers.CharField(),
                'anonymous': serializers.BooleanField(
                    required=False,
                    default=False
                ),
            }
        ),
        responses={
            201: inline_serializer(
                name='SofreCreateResponse',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'detail': serializers.CharField()
                }
            ),
            400: inline_serializer(
                name='SofreCreateError',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'detail': serializers.CharField()
                }
            ),
            404: None,
        }
    )
    @method_decorator(ratelimit(key='ip', rate='5/5m', method='post', block=True))
    def post(self, request, public_ref):
        user = get_object_or_404(User, public_ref=public_ref.upper())
        data = request.data

        if not data.get('name'):

            if data.get('anonymous'):
                data['name'] = settings.ANONYMOUS_USER_NAME_FIELD

            else:
                return Response(
                    {
                        'auth': {
                            'status': (authenticated := request.user.is_authenticated),
                            'user': {
                                'id': request.user.id,
                                'public_ref': request.user.public_ref,
                                'email': request.user.email,
                                'name': request.user.name
                            } if authenticated else 'Anonymous'
                        },
                        'detail': 'name field is required.'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

        if not data.get('content'):
            return Response(
                {
                    'auth': {
                        'status': (authenticated := request.user.is_authenticated),
                        'user': {
                            'id': request.user.id,
                            'public_ref': request.user.public_ref,
                            'email': request.user.email,
                            'name': request.user.name
                        } if authenticated else 'Anonymous'
                    },
                    'detail': 'content field is required.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        data['to_user'] = user
        Letter.objects.create(**data)

        return Response(
            {
                'auth': {
                    'status': (authenticated := request.user.is_authenticated),
                    'user': {
                        'id': request.user.id,
                        'public_ref': request.user.public_ref,
                        'email': request.user.email,
                        'name': request.user.name
                    } if authenticated else 'Anonymous'
                },
                'detail': 'Your Letter instance has been created successfully.'
            },
            status=status.HTTP_201_CREATED
        )


class MySofreAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        responses={
            200: inline_serializer(
                name='MySofreResponse',
                fields={
                    'auth': inline_serializer(
                        name='AuthInfo',
                        fields={
                            'status': serializers.BooleanField(),
                            'user': inline_serializer(
                                name='AuthUser',
                                fields={
                                    'id': serializers.IntegerField(),
                                    'public_ref': serializers.CharField(),
                                    'email': serializers.EmailField(),
                                    'name': serializers.CharField()
                                }
                            )
                        }
                    ),
                    'server_time': serializers.DateTimeField(),
                    'sal_tahvil_time': serializers.DateTimeField(),
                    'sofre': inline_serializer(
                        name='MySofreInfo',
                        fields={
                            'name': serializers.CharField(),
                            'public_ref': serializers.CharField(),
                            'url': inline_serializer(
                                name='MySofreURL',
                                fields={
                                    'relative': serializers.CharField(),
                                    'absolute': serializers.URLField(),
                                }
                            ),
                        }
                    ),
                    'letters': inline_serializer(
                        name='MySofreLetter',
                        fields={
                            'name': serializers.CharField(),
                            'anonymous': serializers.BooleanField(),
                            'content': serializers.CharField(),
                            'date': serializers.DateTimeField(),
                        },
                        many=True,
                    ),
                }
            ),
            401: None,
        }
    )
    def get(self, request):
        server_time = timezone.localtime()
        relative_url = request.user.get_absolute_url()

        response = {
            'auth': {
                'status': (authenticated := request.user.is_authenticated),
                'user': {
                    'id': request.user.id,
                    'public_ref': request.user.public_ref,
                    'email': request.user.email,
                    'name': request.user.name
                } if authenticated else 'Anonymous'
            },
            'server_time': server_time,
            'sal_tahvil_time': SAL_TAHVIL_TIME,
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
