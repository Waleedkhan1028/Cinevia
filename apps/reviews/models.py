from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.movies.models import Movie


class Review(models.Model):

    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name='reviews')
    reviewer_name = models.CharField( max_length=100)
    comment = models.TextField()
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.reviewer_name