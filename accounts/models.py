from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES=(
        ("job_seeker", "Job Seeker"),
        ("recruiter", "Recruiter"),
    )
    role=models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )
    phone_number=models.CharField(
        max_length=50,
        blank=True,
        null=True
        )