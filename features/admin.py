from django.contrib import admin
from features.models import Features, SlideImage, SlideProductImage
from features.forms import SlideImageForm, SlideProductImageForm

admin.site.register(Features)  # no custom form needed

@admin.register(SlideImage)
class SlideImageAdmin(admin.ModelAdmin):
    form = SlideImageForm

@admin.register(SlideProductImage)
class SlideProductImageAdmin(admin.ModelAdmin):
    form = SlideProductImageForm 