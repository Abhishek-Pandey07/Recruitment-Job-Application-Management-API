from rest_framework import generics
from .models import Job
from .serializers import JobSerializer
from companies.permissions import IsRecruiter
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


@extend_schema(
    tags=["Jobs"],
    summary="Create Job",
    description="Recruiter creates a new job posting."
)

class JobCreateView(generics.CreateAPIView):
    serializer_class = JobSerializer
    permission_classes = [
        IsAuthenticated,
        IsRecruiter
    ]

    def perform_create(self, serializer):
        company = serializer.validated_data['company']

        if company.owner != self.request.user:
            raise PermissionDenied(
                'You can only create jobs for your own company.'
            )

        serializer.save()

@extend_schema(
    tags=["Jobs"],
    summary="List Jobs",
    description="Retrieve all available jobs."
)

class JobListView(generics.ListAPIView):
    serializer_class = JobSerializer
    queryset = Job.objects.all()

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = [
        'location',
        'job_type'
    ]

    search_fields = [
        'title',
        'description'
    ]

    ordering_fields = [
        'salary',
        'created_at'
    ]

@extend_schema(
    tags=["Jobs"],
    summary="Job Detail",
    description="Retrieve a single job by ID."
)

class JobDetailView(generics.RetrieveAPIView):
    serializer_class = JobSerializer
    queryset = Job.objects.all()


@extend_schema(
    tags=["Jobs"],
    summary="Update Job",
    description="Recruiter updates an existing job."
)

class JobUpdateView(generics.UpdateAPIView):
    serializer_class = JobSerializer
    queryset = Job.objects.all()

    permission_classes = [
        IsAuthenticated,
        IsRecruiter
    ]

    def perform_update(self, serializer):
        job = self.get_object()

        if job.company.owner != self.request.user:
            raise PermissionDenied(
                'You can update only your jobs.'
            )

        serializer.save()

@extend_schema(
    tags=["Jobs"],
    summary="Delete Job",
    description="Recruiter deletes a job."
)

class JobDeleteView(generics.DestroyAPIView):
    queryset = Job.objects.all()
    serializer_class=JobSerializer
    permission_classes = [
        IsAuthenticated,
        IsRecruiter
    ]

    def perform_destroy(self, instance):
        if instance.company.owner != self.request.user:
            raise PermissionDenied(
                'You can delete only your jobs.'
            )

        instance.delete()