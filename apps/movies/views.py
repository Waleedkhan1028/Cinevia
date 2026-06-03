from rest_framework.viewsets import ReadOnlyModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import get_object_or_404
from django.http import FileResponse
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from apps.reviews.serializers import ReviewSerializer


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
    
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['title', 'description']
    filterset_fields = ['release_date']
    ordering_fields = ['release_date', 'average_rating']
    ordering = ['-release_date']
    
    @action(detail = True, methods=['get'])
    def watch(self, request, pk = None):
        movie = get_object_or_404(Movie, pk = pk)
        return FileResponse(movie.video.open("rb"),
        content_type = "video/mp4")

    @action(detail=True, methods=['get', 'post'])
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
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  
   
       