from django.shortcuts import render
from .models import User
from rest_framework import generics
from .serializers import RegisterSerializer
from drf_spectacular.utils import extend_schema

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
# Create your views here.


@extend_schema(
    tags=["Authentication"],
    summary="Register User",
    description="Register a new Recruiter or Job Seeker."
)

class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all()
    serializer_class=RegisterSerializer


class ProfileView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        
        return Response(
        {'id': request.user.id,
        'username': request.user.username,
        'email': request.user.email,
        'role': request.user.role,}
        )