from django import forms
from .models import Offers
from core.mixins import ImageSizeValidationMixin

class OfferForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Offers
        fields = '__all__'
