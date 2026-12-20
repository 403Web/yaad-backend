import random
import string
from django.contrib.auth.models import BaseUserManager
from django.utils.translation import gettext_lazy as _
from django.db import IntegrityError, transaction


def generate_public_ref():
    return ''.join(random.choices(string.ascii_uppercase, k=6))


class UserManager(BaseUserManager):

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError(_('Email is required.'))
        email = self.normalize_email(email)

        for _ in range(10):
            try:
                with transaction.atomic():
                    user = self.model(
                        email=email,
                        public_ref=generate_public_ref(),
                        **extra_fields
                    )

                    user.set_unusable_password() if not password else user.set_password(password)
                    user.save(using=self._db)

                    return user

            except IntegrityError:
                continue

        raise RuntimeError('Failed to generate unique public ref.')

    def create_superuser(self, email, password, **extra_fields):
        if not password:
            raise ValueError(_('Password must be set.'))

        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)

        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('is_superuser is required to be set True.'))
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('is_staff is required to be set True.'))

        return self.create_user(email=email, password=password, **extra_fields)
