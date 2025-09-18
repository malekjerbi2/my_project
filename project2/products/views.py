from django.shortcuts import render
from .models import Cookie, Cheesecake  

# Vue pour une page simple
# def product(request):
#     return render(request, 'products/product.html')

# Vue pour afficher tous les cookies et cheesecakes
def products(request):
    cookies = Cookie.objects.all()
    cheesecakes = Cheesecake.objects.all()
    return render(request, 'products/products.html', {
        'cookies': cookies,
        'cheesecakes': cheesecakes
    })

def cookies(request):
    cookies = Cookie.objects.all()
    return render(request, 'products/cookies.html', {'cookies': cookies})

def cheesecakes(request):
    cheesecakes = Cheesecake.objects.all()
    return render(request, 'products/cheesecakes.html', {'cheesecakes': cheesecakes})


#api
from rest_framework import viewsets
from .models import Cookie, Cheesecake
from .serializers import CookieSerializer, CheesecakeSerializer

class CookieViewSet(viewsets.ModelViewSet):
    queryset = Cookie.objects.all()
    serializer_class = CookieSerializer

class CheesecakeViewSet(viewsets.ModelViewSet):
    queryset = Cheesecake.objects.all()
    serializer_class = CheesecakeSerializer


