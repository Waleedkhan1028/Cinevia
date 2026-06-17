from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SignupViewSet, UserViewSet

router = DefaultRouter()
router.register(r'signup', SignupViewSet, basename='signup')
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path('', include(router.urls)),
]

