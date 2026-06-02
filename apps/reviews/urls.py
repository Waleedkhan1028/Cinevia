from .views import ReviewViewSet
from django.urls import path, include
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r"reviews", ReviewViewSet, basename="reviews")
urlpatterns = [
    path("", include(router.urls)),
]
