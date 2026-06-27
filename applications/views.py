from django.shortcuts import render
from drf_spectacular.utils import extend_schema

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from .models import Application
from .serializers import ApplicationSerializer, ApplicationStatusSerializer
from accounts.permissions import IsJobSeeker
from companies.permissions import IsRecruiter
from jobs.models import Job
from rest_framework.permissions import BasePermission
from rest_framework.parsers import MultiPartParser, FormParser

# Create your views here.

@extend_schema(
    tags=["Applications"],
    summary="Apply Job",
    description="Candidate applies for a job with resume."
)

class ApplyJobView(
    generics.CreateAPIView
):

    serializer_class = (
        ApplicationSerializer
    )

    permission_classes = [
        IsAuthenticated,
        IsJobSeeker
    ]

    parser_classes = [
        MultiPartParser,
        FormParser
    ]

    def perform_create(
        self,
        serializer
    ):
        job = serializer.validated_data["job"]

        if Application.objects.filter(
            applicant=self.request.user,
            job=job
        ).exists():
            raise ValidationError(
                "You already applied for this job."
            )
        serializer.save(
            applicant=self.request.user
        )

@extend_schema(
    tags=["Applications"],
    summary="Applicant List",
    description="Recruiter views all applicants."
)

class JobApplicantsView(generics.ListAPIView):
    serializer_class= ApplicationSerializer
    permission_classes=[
        IsAuthenticated,
        IsRecruiter
    ]
    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Application.objects.none()
        
        job_id=self.kwargs['job_id']
        
        job=Job.objects.get(id=job_id)
        if job.company.owner!= self.request.user:
            raise self.permission_denied(
                'You can view only your own job applicants.'
            )
        return Application.objects.filter(
            job=job
        )

@extend_schema(
    tags=["Applications"],
    summary="Shortlist Candidate",
    description="Recruiter shortlists a candidate."
)
class ApplicationStatusUpdateView(generics.UpdateAPIView):
    serializer_class = ApplicationStatusSerializer
    queryset = Application.objects.all()

    permission_classes = [
        IsAuthenticated,
        IsRecruiter
    ]

    def perform_update(self, serializer):
        application = self.get_object()

        if application.job.company.owner != self.request.user:
            raise PermissionDenied(
                "Not Your Applicant."
            )

        serializer.save()