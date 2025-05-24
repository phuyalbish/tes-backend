from django.contrib import admin

from .models import (Brands, Categories, ProductImages, Products,
                     ProductSpecifications)

admin.site.register(Categories)
admin.site.register(Brands)
admin.site.register(Products)
admin.site.register(ProductSpecifications)
admin.site.register(ProductImages)
