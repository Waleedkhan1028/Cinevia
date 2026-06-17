from rest_framework import serializers
from .models import Watchlist
from apps.movies.serializers import MovieSerializer


class WatchlistSerializer(serializers.ModelSerializer):
   
    movie_detail = MovieSerializer(source='movie', read_only=True)

    class Meta:
        model = Watchlist
        fields = ['id','user', 'movie', 'movie_detail', 'created_at']
        read_only_fields = ['id', 'created_at']

   

  