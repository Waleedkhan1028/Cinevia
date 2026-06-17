from rest_framework.viewsets import ReadOnlyModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import get_object_or_404
from django.http import FileResponse
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.reviews.serializers import ReviewSerializer
import requests
from django.conf import settings

from .models import Movie
from .serializers import MovieSerializer
from .filters import MovieFilter
from django.db.models import Avg
from django.db.models.functions import Round
from django.core.cache import cache
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import AccessToken



class MovieViewSet(ReadOnlyModelViewSet):
    
    queryset = Movie.objects.annotate(average_rating=Round(Avg('reviews__rating'), 1))
    serializer_class = MovieSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['title', 'description']
    filterset_class = MovieFilter         
    ordering_fields = ['release_date', 'average_rating']
    ordering = ['release_date']
    
    
    def list(self, request, *args, **kwargs):
        cache_key = request.get_full_path()

        cached_data = cache.get(cache_key)
        if cached_data:
            print(f"Cache Hit: {cache_key}")
            return Response(cached_data)
        print(f"Cache Miss: {cache_key}")

        queryset = self.filter_queryset(self.queryset)

        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            paginated_response = self.get_paginated_response(serializer.data)
            cache.set(cache_key, paginated_response.data, 60 * 5)
            return paginated_response

      
        serializer = self.get_serializer(queryset, many=True)
        data = serializer.data
        cache.set(cache_key, data, 60 * 5)
        return Response(data)
    
    
    
    @action(detail=False, methods=['get'], permission_classes=[AllowAny])
    def tmdb_movies(self, request):
        page = request.query_params.get('page', '1')
        search = request.query_params.get('search', '').strip()
        if search:
            url = f"https://api.themoviedb.org/3/search/movie?query={search}&page={page}"
        else:
            url = f"https://api.themoviedb.org/3/movie/popular?page={page}"

        headers = {
            "accept": "application/json",
            "Authorization": f"Bearer {settings.TMDB_BEARER_TOKEN}"
        }

        response = requests.get(url, headers=headers)

        return Response(response.json())
    
    
    
    @action(detail=False, methods=['get'], permission_classes=[AllowAny])
    def tmdb_detail(self, request):
       tmdb_id = request.query_params.get('tmdb_id')
       url = f"https://api.themoviedb.org/3/movie/{tmdb_id}"

       headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {settings.TMDB_BEARER_TOKEN}"}
       response = requests.get(url, headers=headers)
       return Response(response.json())
    
    
    @action(detail=True, methods=['get'], permission_classes=[AllowAny])
    def watch(self, request, pk=None):
        token = request.query_params.get('token')
        if not token:
            return Response({"detail": "Authentication credentials were not provided."}, status=401)
        try:
            AccessToken(token)
        except Exception:
            return Response({"detail": "Token is invalid or expired."}, status=401)
            
        movie = get_object_or_404(Movie, pk=pk)
        return FileResponse(movie.video.open("rb"),
                            content_type="video/mp4")
        
        
        

    @action(detail=True, methods=['get', 'post'], serializer_class=ReviewSerializer)
    def reviews(self, request, pk=None):
        movie = get_object_or_404(Movie, pk=pk)
        if request.method == 'GET':
            reviews = movie.reviews.all()
           
            serializer = ReviewSerializer(reviews, many=True)
            return Response(serializer.data)
        
        elif request.method == 'POST':
            data = request.data.copy()
            data['movie'] = movie.id
            serializer = ReviewSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=201)
            return Response(serializer.errors, status=400)

       
       
       
       
       
