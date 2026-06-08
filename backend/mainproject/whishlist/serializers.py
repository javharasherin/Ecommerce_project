from rest_framework import serializers
from .models import Whishlist

class WhishlistSerializer(serializers.ModelSerializer):
    class Meta:
        model=Whishlist
        fields='__all__'