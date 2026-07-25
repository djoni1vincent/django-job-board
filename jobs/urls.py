from django.urls import path

from .views import JobCreateView, JobDeleteView, JobDetailView, JobListView

app_name = "jobs"

urlpatterns = [
    path("", JobListView.as_view(), name="job-list"),
    path("<int:pk>/", JobDetailView.as_view(), name="job-detail"),
    path("create/", JobCreateView.as_view(), name="job-create"),
    path("<int:pk>/delete/", JobDeleteView.as_view(), name="job-delete"),
]
