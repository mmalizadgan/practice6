from django.db import models
from django.utils import timezone

class Posts(models.Model):
    title = models.CharField(max_length=25)
    caption =models.TextField()
    status =models.BooleanField(default=False)
    create_time = models.DateTimeField(default= timezone.now)
    published_time = models.DateTimeField(default=timezone.now)
    counted_view = models.IntegerField(default=0)
