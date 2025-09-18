#from django.contrib import admin
#from .models import Product
# Register your models here.
#admin.site.register(Product)
from django.contrib import admin
from .models import Cookie, Cheesecake  # or Category, Product

class CookieAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'available', 'category']
    list_display_links = ['name']
    list_editable = ['price', 'available', 'category']
    search_fields = ['name', 'price', 'available']
    list_filter = ['category', 'price', 'available']


class ChessecakeAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'available',]
    list_display_links = ['name']
    list_editable = ['price', 'available']
    search_fields = ['name', 'price', 'available']
    list_filter = ['price', 'available']



admin.site.register(Cookie, CookieAdmin)
admin.site.register(Cheesecake, ChessecakeAdmin)

admin.site.site_header = 'sweet cherry'
admin.site.site_title = 'sweet cherry'