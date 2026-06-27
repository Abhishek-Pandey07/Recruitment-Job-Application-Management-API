from django.db import models
from accounts.models import User

# Create your models here.

class CandidateProfile(models.Model):
    user= models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    phone=models.CharField(
        max_length=15
    )
    skills=models.TextField()

    experience=models.PositiveIntegerField(
        default=0
    )
    education=models.CharField(
        max_length=255
    )
    github_url=models.URLField(
        blank=True,
        null=True
    )
    linkedin_url=models.URLField(
        default=True,
        null=True
    )
    bio=models.TextField(
        blank=True
    )

    created_at=models.DateTimeField(
        auto_now_add=True
    )
    updated_at=models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.user.username