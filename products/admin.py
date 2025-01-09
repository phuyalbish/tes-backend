from django.contrib import admin
from .models import Categories, Products, ProductImages, ProductSpecifications

admin.site.register(Categories)
admin.site.register(Products)
admin.site.register(ProductSpecifications)
admin.site.register(ProductImages)

