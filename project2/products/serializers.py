#api
from rest_framework import serializers
from .models import Cookie
from .models import Cheesecake

class CookieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cookie
        fields = ['id', 'name', 'content', 'price', 'image', 'available', 'category']

class CheesecakeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cheesecake
        fields = ['id', 'name', 'content', 'price', 'image', 'available']