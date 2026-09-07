from django.shortcuts import render

# Create your views here.

# Написать реальную таску — `notify_subscribers_for_job(job_id)`:
# находит все `Subscription`, у которых `keyword` встречается в `job.title` 
# или `job.description`, и создаёт `Notification` для каждого совпавшего пользователя.

