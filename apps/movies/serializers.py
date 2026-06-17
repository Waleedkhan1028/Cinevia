from rest_framework import serializers
from .models import Movie
from apps.reviews.serializers import ReviewSerializer

class MovieSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    average_rating = serializers.FloatField(read_only=True)

        
    class Meta:
        model = Movie
        fields = ['id', 'title', 'poster', 'video', 'description', 'release_date', 'duration', 'reviews', 'average_rating']
