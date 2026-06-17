from django.db import models
from django.contrib.auth.models import User
from apps.movies.models import Movie


class Watchlist(models.Model):
  
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='watchlist')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='watchlisted_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.movie.title}"
