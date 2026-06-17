from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User

from .serializers import SignupSerializer, UserSerializer



class SignupViewSet(ModelViewSet):
   
   
    queryset = User.objects.all()
    serializer_class = SignupSerializer
    permission_classes = [AllowAny]



class UserViewSet(ModelViewSet):
   
   
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def me(self, request):
       
        serializer = UserSerializer(request.user)
        return Response(serializer.data)