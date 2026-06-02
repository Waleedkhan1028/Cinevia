from django.shortcuts import render
from rest_framework.viewsets import ReadOnlyModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .models import Movie
from .serializers import MovieSerializer
from django.db.models import Avg
from django.db.models.functions import Round 

from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from django.views.decorators.vary import vary_on_cookie


@method_decorator(cache_page(60 * 2), name='list')
@method_decorator(vary_on_cookie, name='list')
class MovieViewSet(ReadOnlyModelViewSet):
    
    queryset = Movie.objects.annotate(average_rating=Round(Avg('reviews__rating'), 1))
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['title', 'average_rating']
    
  
   
       