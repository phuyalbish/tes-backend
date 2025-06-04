from django import forms
from .models import SlideImage, SlideProductImage
from core.mixins import ImageSizeValidationMixin  # your mixin

class SlideImageForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = SlideImage
        fields = '__all__'

class SlideProductImageForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = SlideProductImage
        fields = '__all__'
