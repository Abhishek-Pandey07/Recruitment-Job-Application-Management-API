from django.db import models
from applications.models import Application

# Create your models here.

class Interview(models.Model):
    STATUS_CHOICES=(
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'cancelled')
    )
    application=models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name='interviews'
    )
    interview_date=models.DateField()
    interview_time=models.TimeField()

    mode=models.CharField(
        max_length=100
    )
    
    meeting_link = models.URLField(
        blank=True,
        null=True
    )

    status=models.CharField(
    max_length=100,
    choices=STATUS_CHOICES,
    default='scheduled'
    )

    created_at=models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"Interview "
            f"{self.application.id}"
        )