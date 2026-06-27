from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Company
from .serializers import ComapnySerializer
from .permissions import IsRecruiter
from drf_spectacular.utils import extend_schema

# Create your views here.

@extend_schema(
    tags=["Companies"],
    summary="Create Company",
    description="Recruiter creates a company profile."
)

class CompanyCreateView(generics.CreateAPIView):
    serializer_class= ComapnySerializer
    permission_classes=[
        IsAuthenticated, IsRecruiter
        ]
    def perform_create(self, serializer):
        serializer.save(
            owner=self.request.user
        )

@extend_schema(
    tags=["Companies"],
    summary="List Companies",
    description="Retrieve all companies."
)

class CompanyListView(generics.ListAPIView):
    serializer_class=ComapnySerializer
    queryset=Company.objects.all()

@extend_schema(
    tags=["Companies"],
    summary="Company Detail",
    description="Recruiter detail company."
)
class CompanyDetailView(generics.RetrieveAPIView):
    serializer_class=ComapnySerializer
    queryset=Company.objects.all()