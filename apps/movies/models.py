from django.db import models

# Create your models here.

class Movie(models.Model):
  
    title = models.CharField(max_length=255)
    description = models.TextField()
    release_date = models.DateField()
    duration = models.PositiveIntegerField()
    poster = models.ImageField(
        upload_to='api/movies'
    )
    video = models.FileField(upload_to='api/movie')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.title}"
    