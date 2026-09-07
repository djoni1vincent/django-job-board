from django.db.models import Q
from django.views.generic import CreateView, DeleteView, DetailView, ListView

from .models import Job


class JobListView(ListView):
    model = Job
    template_name = "jobs/job_list.html"

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get("q")
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q)
                | Q(description__icontains=q)
                | Q(industry__icontains=q)
            )
        return queryset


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
