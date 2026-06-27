from rest_framework import serializers
from .models import Application

class ApplicationSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Application

        fields = "__all__"

        read_only_fields = (
            "applicant",
            "status",
            "applied_at",
        )

class ApplicationStatusSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Application

        fields = ['status']


def validate_resume(
    self,
    value
):

    if not value.name.endswith(".pdf"):

        raise serializers.ValidationError(
            "Only PDF files allowed."
        )

    return value