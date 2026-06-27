from .models import CandidateProfile
from rest_framework import serializers

class CandidateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CandidateProfile
        fields= '__all__'

        read_only_fields=(
            'user',
            'created_at',
            'updated_at',
        )