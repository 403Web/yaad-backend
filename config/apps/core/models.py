from django.db import models
from django.contrib.auth import get_user_model
from django.conf import settings


class Letter(models.Model):
    to_user = models.ForeignKey(
        get_user_model(), on_delete=models.CASCADE, related_name='letters'
    )
    name = models.CharField(max_length=255)
    content = models.TextField()
    anonymous = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if (
            self.name.lower() == 'anonymous' or
            self.name == settings.ANONYMOUS_USER_NAME_FIELD
        ):
            self.anonymous = True

        if self.anonymous:
            self.name = settings.ANONYMOUS_USER_NAME_FIELD

        return super().save(*args, **kwargs)
