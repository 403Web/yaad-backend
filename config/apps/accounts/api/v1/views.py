import secrets
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework import status
from mail_templated import EmailMessage
from django.conf import settings

from .serializers import RequestCodeSerializer, VerifyCodeSerializer
from .utils import EmailThread
from ...models import AuthOTP


User = get_user_model()


class RequestCodeAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RequestCodeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email'].strip().lower()
        user = User.objects.filter(email__iexact=email).first()

        if user is None:
            user = User.objects.create_user(email=email)

        code = f'{secrets.randbelow(1000000):06d}'

        AuthOTP.objects.update_or_create(
            email=email,
            defaults={
                'code_hash': make_password(code),
                'expires_at': timezone.now() + timedelta(minutes=10),
                'attempts': 0,
            }
        )

        email_obj = EmailMessage(
            'otp.tpl',
            {'code': code},
            settings.EMAIL_HOST_USER,
            [email]
        )

        EmailThread(email_obj).start()

        return Response(
            {
                'detail': 'If the email can receive authentication codes, a code has been sent.'
            },
            status=status.HTTP_200_OK
        )


class VerifyCodeAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = VerifyCodeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email'].strip().lower()
        code = serializer.validated_data['code']

        try:
            otp = AuthOTP.objects.get(email=email)
        except AuthOTP.DoesNotExist:
            return Response(
                {'detail': 'Invalid or expired code.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if timezone.now() > otp.expires_at:
            otp.delete()
            return Response(
                {'detail': 'Code has expired. Request a new one.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if otp.attempts >= 5:
            otp.delete()
            return Response(
                {'detail': 'Too many attempts. Request a new code.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not check_password(code, otp.code_hash):
            otp.attempts += 1
            otp.save(update_fields=['attempts'])

            return Response(
                {'detail': 'Invalid code.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            return Response(
                {'detail': 'Account not found.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            otp.delete()

            token, created = Token.objects.get_or_create(user=user)

        return Response(
            {
                'detail': 'Authentication successful.',
                'user': {
                    'id': user.id,
                    'email': user.email,
                },
                'token': token.key,
            },
            status=status.HTTP_200_OK
        )


class DiscardTokenAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.user.auth_token.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)






from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.authentication import TokenAuthentication


class TestAuthAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            'user': str(request.user),
            'user_id': request.user.pk if request.user.is_authenticated else None,
            'is_authenticated': request.user.is_authenticated,
            'auth': str(request.auth) if request.auth else None,
            'authenticator': (
                request.successful_authenticator.__class__.__name__
                if request.successful_authenticator else None
            ),
        })
