from django.contrib import admin

from cat.models import Category, Product

admin.site.register(Category)
admin.site.register(Product)