from django.db import models
from django.utils import timezone


# Create your models here.
class MediaFormat(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=200)
    release_date = models.DateField()
    media_formats = models.ManyToManyField(MediaFormat)

    added_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
