from django.shortcuts import render
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError, PermissionDenied
from .models import Offer
from .serializers import OfferSerializer
from interviews.models import Interview
from companies.permissions import IsRecruiter

# Create your views here.

@extend_schema(
    tags=["Offers"],
    summary="Create Offer",
    description="Recruiter creates an offer."
)

class OfferCreateView(generics.CreateAPIView):

    serializer_class = OfferSerializer

    permission_classes = [
        IsAuthenticated,
        IsRecruiter
    ]

    def perform_create(self, serializer):

        interview = serializer.validated_data[
            "interview"
        ]

        if interview.status != "completed":

            raise ValidationError(
                "Interview must be completed first."
            )

        if (
            interview.application
            .job.company.owner
            != self.request.user
        ):

            raise PermissionDenied(
                "Not your interview."
            )

        serializer.save()

@extend_schema(
    tags=["Offers"],
    summary="Offer List",
    description="Retrieve all offers."
)

class OfferListView(generics.ListAPIView):

    serializer_class = OfferSerializer

    queryset = Offer.objects.all()


@extend_schema(
    tags=["Offers"],
    summary="Offer Detail",
    description="Retrieve offer details."
)

class OfferDetailView(generics.RetrieveAPIView):
    serializer_class = OfferSerializer
    queryset = Offer.objects.all()