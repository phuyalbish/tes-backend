from django import forms
from .models import Certifications
from core.mixins import ImageSizeValidationMixin 


class CertificationsImageForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Certifications
        fields = '__all__'
