from django.urls import path
from .views import CandidateProfileCreateView, CandidateProfileDetailView, CandidateProfileUpdateView

urlpatterns = [
    path('profile/create/', CandidateProfileCreateView.as_view(), name= 'profile-create'),
    path('profile/detail/', CandidateProfileDetailView.as_view(), name= 'profile-detail'),
    path('profile/update/', CandidateProfileUpdateView.as_view(), name= 'profile-update'),

]
