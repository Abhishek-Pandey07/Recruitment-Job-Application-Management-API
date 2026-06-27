from django.urls import path
from .views import ApplyJobView, JobApplicantsView, ApplicationStatusUpdateView

urlpatterns = [
    path("applications/apply/", ApplyJobView.as_view(), name="apply-job"),
    path("applications/job/<int:job_id>/", JobApplicantsView.as_view(), name="job-applicants"),
    path("applications/<int:pk>/status/", ApplicationStatusUpdateView.as_view(), name="application-status"),
]