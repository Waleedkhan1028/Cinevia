from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Watchlist
from .serializers import WatchlistSerializer



class WatchlistViewSet(ModelViewSet):
   
    queryset  = Watchlist.objects.all()
    serializer_class = WatchlistSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'movie_id'


    def get_queryset(self):
        
        return self.queryset.filter(user=self.request.user).select_related('movie')
