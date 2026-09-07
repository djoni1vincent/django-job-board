# your_app/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver

from jobs.models import Job
from notifications.tasks import notify_subscribers_for_job


@receiver(post_save, sender=Job)
def send_notifications(sender, instance, created, **kwargs):
    # The 'created' flag is True ONLY when a new record is inserted
    if created:
        notify_subscribers_for_job.delay(
            job_id=instance.id,
        )
