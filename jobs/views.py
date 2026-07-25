from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView

from .models import Job


class JobListView(ListView):
    model = Job
    template_name = "jobs/job_list.html"


class JobDetailView(DetailView):
    model = Job
    template_name = "jobs/job_detail.html"


class JobCreateView(CreateView):
    model = Job
    template_name = "jobs/job_create.html"
    fields = ["title", "industry", "description", "company", "location"]
    success_url = "/jobs/"


class JobDeleteView(DeleteView):
    model = Job
    success_url = "/jobs/"
    template_name = "jobs/job_confirm_delete.html"
