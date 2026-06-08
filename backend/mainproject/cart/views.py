from django.shortcuts import render
from rest_framework import viewsets
from .models import CartItem
from .serializers import CartSerializer

# Create your views here.
class  CartViewset(viewsets.ModelViewSet):
    queryset=CartItem.objects.all()
    serializer_class=CartSerializer