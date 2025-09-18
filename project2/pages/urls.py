from django.urls import path, include 
from . import views

urlpatterns = [
    path('', views.accueil,name='home'),
    path('about', views.about,name='about'),
    path('account', views.account,name='account'),
    path('accounts/', include('django.contrib.auth.urls')),
]
