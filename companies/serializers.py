from rest_framework import serializers
from .models import Company


class ComapnySerializer(serializers.ModelSerializer):
    class Meta:
        model= Company
        fields='__all__'
        read_only_fields=(
            'owner',
            'created_at',
        )