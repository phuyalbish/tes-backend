from django.contrib import admin
from products.forms import CategoriesForm, BrandForm, ProductImagesForm, ProductForm

from .models import (Brands, Categories, ProductImages, Products,
                     ProductSpecifications)

admin.site.register(ProductSpecifications)

@admin.register(Categories)
class OffersAdmin(admin.ModelAdmin):
    form = CategoriesForm


@admin.register(Brands)
class OffersAdmin(admin.ModelAdmin):
    form = BrandForm



@admin.register(Products)
class OffersAdmin(admin.ModelAdmin):
    form = ProductForm


@admin.register(ProductImages)
class OffersAdmin(admin.ModelAdmin):
    form = ProductImagesForm