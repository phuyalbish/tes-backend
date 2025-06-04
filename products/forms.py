from django import forms
from .models import Categories, Brands, Products, ProductImages
from core.mixins import ImageSizeValidationMixin

class CategoriesForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Categories
        fields = '__all__'

class BrandForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Brands
        fields = '__all__'

class ProductForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Products
        fields = '__all__'

class ProductImagesForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = ProductImages
        fields = '__all__'
