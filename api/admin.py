from django.contrib import admin
from .models import Product, Cart
from .models import Order

admin.site.register(Order)
admin.site.register(Product)
admin.site.register(Cart)