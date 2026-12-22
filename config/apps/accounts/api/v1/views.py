import secrets
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework import status
from mail_templated import EmailMessage
from django.conf import settings
from django.contrib.auth import logout

from .serializers import (
    RegisterSerializer,
    SignInSerializer,
    VerifyCodeSerializer,
    ChangeNameSerializer
)
from .utils import EmailThread
from ...models import AuthOTP


User = get_user_model()


class RegisterAPIView(APIView):

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get('email').strip().lower()
        name = serializer.validated_data.get('name')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            user = User.objects.create_user(email=email, name=name)

        code = f'{secrets.randbelow(1000000):06d}'

        AuthOTP.objects.update_or_create(
            user=user,
            defaults={
                'code_hash': make_password(code),
                'expires_at': timezone.now() + timedelta(minutes=10),
                'attempts': 0,
            }
        )

        email_obj = EmailMessage(
            'otp.tpl',
            {
                'code': code,
                'font_url': settings.CONFIG('UNIXEL_FONT_URL')
            },
            settings.EMAIL_HOST_USER,
            [user.email]
        )

        EmailThread(email_obj).start()

        return Response(
            {
                'detail': 'If the email can receive authentication codes, a code has been sent.'
            },
            status=status.HTTP_200_OK
        )


class SignInAPIView(APIView):

    def post(self, request):
        if request.user.is_authenticated:
            return Response(
                {'detail': 'Already authenticated'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = SignInSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email'].strip().lower()
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {
                    'detail': 'If an account with this email exists, a code has been sent.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        code = f'{secrets.randbelow(1000000):06d}'

        AuthOTP.objects.update_or_create(
            user=user,
            defaults={
                'code_hash': make_password(code),
                'expires_at': timezone.now() + timedelta(minutes=10),
                'attempts': 0,
            }
        )

        email_obj = EmailMessage(
            'otp.tpl',
            {
                'code': code,
                'font_url': settings.CONFIG('UNIXEL_FONT_URL')
            },
            settings.EMAIL_HOST_USER,
            [user.email]
        )

        EmailThread(email_obj).start()

        return Response(
            {
                'detail': 'If an account with this email exists, a code has been sent.'
            },
            status=status.HTTP_200_OK
        )


class VerifyCodeAPIView(APIView):

    def post(self, request):
        serializer = VerifyCodeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get('email').strip().lower()
        code = serializer.validated_data.get('code')

        try:
            otp = AuthOTP.objects.get(user=User.objects.get(email=email))
        except (AuthOTP.DoesNotExist, User.DoesNotExist):
            return Response(
                {'detail': 'Invalid or expired code.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if timezone.now() > otp.expires_at:
            otp.delete()
            return Response(
                {'detail': f'Code has expired.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if otp.attempts >= 5:
            otp.delete()
            return Response(
                {'detail': f'Too many attempts.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not check_password(code, otp.code_hash):
            otp.attempts += 1
            otp.save(update_fields=['attempts'])

            return Response(
                {'detail': 'Invalid code.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = otp.user

        with transaction.atomic():
            otp.delete()
            token, _ = Token.objects.get_or_create(user=user)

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


class DestroyExpiredOTPAPIView(APIView):

    def post(self, request):
        AuthOTP.objects.filter(expires_at__lt=timezone.now()).delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


class ChangeNameAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'name': request.user.name})

    def post(self, request):
        serializer = ChangeNameSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = request.user
        name = serializer.validated_data.get('name')

        user.name = name
        user.save(update_fields=['name'])

        return Response({'name': request.user.name})


class DeleteAccountAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        user = request.user
        logout(request)
        user.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
