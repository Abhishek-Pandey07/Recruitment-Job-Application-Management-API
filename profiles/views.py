from django.shortcuts import render
from drf_spectacular.utils import extend_schema

from .models import CandidateProfile
from .serializers import CandidateProfileSerializer
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsJobSeeker
from rest_framework.exceptions import ValidationError

# Create your views here.

@extend_schema(
    tags=["Profiles"],
    summary="Create Candidate Profile",
    description="Candidate creates their profile."
)

class CandidateProfileCreateView(generics.CreateAPIView):
    serializer_class=CandidateProfileSerializer

    permission_classes=[
        IsAuthenticated,
        IsJobSeeker
    ]
    def perform_create(self, serializer):
        if CandidateProfile.objects.filter(user=self.request.user).exists():
            raise ValidationError('Profile Already Existed')
        serializer.save(user=self.request.user)

@extend_schema(
    tags=["Profiles"],
    summary="View Profile",
    description="Retrieve logged-in candidate profile."
)
class CandidateProfileDetailView(generics.RetrieveAPIView):
    serializer_class=CandidateProfileSerializer

    def get_object(self):
        return CandidateProfile.objects.get(
            user=self.request.user
        )

@extend_schema(
    tags=["Profiles"],
    summary="Update Profile",
    description="Candidate updates their profile."
)

class CandidateProfileUpdateView(generics.UpdateAPIView):
    serializer_class=CandidateProfileSerializer

    permission_classes=[
        IsAuthenticated,
        IsJobSeeker
    ]
    def get_object(self):
        return CandidateProfile.objects.get(
            user=self.request.user
        )