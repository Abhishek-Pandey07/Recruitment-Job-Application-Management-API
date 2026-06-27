from django.db import models
from django.conf import settings

# Create your models here.

class Company(models.Model):
    name=models.CharField(
        max_length=255
        )
    description=models.TextField()

    website=models.URLField(
        blank=True,
        null=True
    )
    location=models.CharField(
        max_length=255
    )
    owner=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='companies'
    )
    created_at=models.DateTimeField(
        auto_now_add=True
    )
    def __str__(self):
        return self.name