from django.urls import path
from .views import JobCreateView, JobDetailView, JobListView, JobUpdateView, JobDeleteView

urlpatterns = [
    path('jobs/create/', JobCreateView.as_view(), name='job-create'),
    path('jobs/', JobListView.as_view(), name='job-list'),
    path("jobs/<int:pk>/", JobDetailView.as_view(), name="job-detail"),
    path("jobs/<int:pk>/update/", JobUpdateView.as_view(), name="job-update"),
    path("jobs/<int:pk>/delete/", JobDeleteView.as_view(), name="job-delete"),
]
