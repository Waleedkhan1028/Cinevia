
import django_filters
from .models import Movie


class MovieFilter(django_filters.FilterSet):
    
    release_date__year = django_filters.NumberFilter(
        field_name='release_date',
        lookup_expr='year',
        label='Release Year',
    )

    
    min_rating = django_filters.NumberFilter(
        field_name='average_rating',
        lookup_expr='gte',
        label='Minimum Rating',
    )
    max_rating = django_filters.NumberFilter(
        field_name='average_rating',
        lookup_expr='lte',
        label='Maximum Rating',
    )

    class Meta:
        model = Movie
        fields = [ 'release_date__year']
