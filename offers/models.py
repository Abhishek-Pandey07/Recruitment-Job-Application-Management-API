from django.db import models
from interviews.models import Interview

# Create your models here.

class Offer(models.Model):
    
    STATUS_CHOICES=(
        ('selected', 'Selected'),
        ('rejected', 'Rejected'),
        ('offered', 'Offered'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    )
    interview=models.OneToOneField(
        Interview,
        on_delete=models.CASCADE,
        related_name='offer'
    )
    offered_salary=models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    joining_date=models.DateField(
        null=True,
        blank=True
    )
    note=models.TextField(
        blank=True
    )
    status=models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
    )
    created_at=models.DateTimeField(
        auto_now_add=True
    )
    def __str__(self):
        return (f'{self.interview.id} - {self.status}')