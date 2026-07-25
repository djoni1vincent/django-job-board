from django.views.generic import CreateView, DetailView, ListView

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
