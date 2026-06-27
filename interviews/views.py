from django.shortcuts import render
from drf_spectacular.utils import extend_schema

from .serializers import InterviewSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from rest_framework.exceptions import PermissionDenied, ValidationError
from .models import Interview
from companies.permissions import IsRecruiter
from applications.models import Application

# Create your views here.

@extend_schema(
    tags=['Interview'],
    summary = 'Schedule Interview',
    description= 'Recruiter schedules an Interview.'
)
class InterviewCreateView(generics.CreateAPIView):
    serializer_class=InterviewSerializer
    
    permission_classes=[
        IsAuthenticated,
        IsRecruiter
    ]
    
    def perform_create(self, serializer):
        application=serializer.validated_data['application']

        if application.status!='shortlisted':
            raise ValidationError(
                'Only shortlisted candidates can be interviwed'
            )
        if application.job.company.owner != self.request.user:
            raise PermissionDenied(
                'Not your applicant.'
            )
        serializer.save()

@extend_schema(
    tags=["Interviews"],
    summary="Interview List",
    description="Retrieve all interviews."
)

class InterviewListView(generics.ListAPIView):
    serializer_class=InterviewSerializer
    queryset=Interview.objects.all()

class InterviewDetailView(generics.RetrieveAPIView):
    serializer_class=InterviewSerializer
    queryset=Interview.objects.all()


@extend_schema(
    tags=["Interviews"],
    summary="Update Interview Status",
    description="Update interview status."
)

class InterviewStatusUpdateView(generics.UpdateAPIView):
    serializer_class=InterviewSerializer
    queryset = Interview.objects.all()
    permission_classes=[
        IsAuthenticated,
        IsRecruiter
    ]
    def perform_update(self, serializer):
        interview=self.get_object()

        if (interview.application.job.company.owner!=self.request.user):
            raise PermissionDenied(
                'Not your interview.'
            )
        serializer.save()