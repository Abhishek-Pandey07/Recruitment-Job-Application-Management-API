from django.urls import path
from .views import InterviewCreateView, InterviewDetailView, InterviewListView, InterviewStatusUpdateView
urlpatterns = [
    path('interviews/create/', InterviewCreateView.as_view(), name='interview-create'),
    path('interviews/', InterviewListView.as_view(), name='interview-list'),
    path('interviews/<int:pk>/', InterviewDetailView.as_view(), name='interview-detail'),
    path("interviews/<int:pk>/status/", InterviewStatusUpdateView.as_view(), name="interview-status"),
]
