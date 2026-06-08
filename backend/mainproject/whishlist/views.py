from django.shortcuts import render
from .models import Whishlist
from rest_framework import viewsets
from .serializers import WhishlistSerializer

# Create your views here.
class WishlistViewset(viewsets.ModelViewSet):
    queryset=Whishlist.objects.all()
    serializer_class=WhishlistSerializer