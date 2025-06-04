from django import forms
from .models import Students
from core.mixins import ImageSizeValidationMixin

class StudentForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Students
        fields = '__all__'
