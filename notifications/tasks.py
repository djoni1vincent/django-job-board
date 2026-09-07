from celery import shared_task

from jobs.models import Job
from subscriptions.models import Subscription

from .models import Notification


@shared_task
def notify_subscribers_for_job(job_id):
    job = Job.objects.get(pk=job_id)
    subscriptions = Subscription.objects.select_related("user").all()
    for subscription in subscriptions:
        if (
            subscription.keyword.lower() in job.title.lower()
            or subscription.keyword.lower() in job.industry.lower()
            or subscription.keyword.lower() in job.description.lower()
        ):
            Notification.objects.create(
                user=subscription.user,
                job=job,
                message=f"New job match: {job.title}",
            )
