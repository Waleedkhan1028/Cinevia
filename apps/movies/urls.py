from .views import MovieViewSet
from django.urls import path, include
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r"movies", MovieViewSet, basename="movies")
urlpatterns = [
    path("", include(router.urls)),
]
