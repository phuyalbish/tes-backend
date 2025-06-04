from django import forms
from .models import Trainings, TrainingImages
from core.mixins import ImageSizeValidationMixin

class TrainingForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = Trainings
        fields = '__all__'

class TrainingImageForm(ImageSizeValidationMixin, forms.ModelForm):
    class Meta:
        model = TrainingImages
        fields = '__all__'
