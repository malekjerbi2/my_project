from django.urls import path, include
from . import views

from rest_framework.routers import DefaultRouter
from .views import CookieViewSet, CheesecakeViewSet
 
router = DefaultRouter()
router.register(r'cookies', CookieViewSet)
router.register(r'cheesecakes', CheesecakeViewSet)

urlpatterns = [
    #path('product', views.product, name='product'),
    path('', views.products, name='products'),
    path('cookies/', views.cookies, name='cookies'),
    path('cheesecakes/', views.cheesecakes, name='cheesecakes'),
    path('api/', include(router.urls)),

]