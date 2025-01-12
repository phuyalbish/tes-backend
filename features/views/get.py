from rest_framework import status
from core.permissions import  GenericsAllowAnyAPIView

from features.serializers import FeatureSerializer, SlideImageSerializer
from features.models import Features, SlideImage


class ListAllFeatureView(GenericsAllowAnyAPIView):
    serializer_class = FeatureSerializer
    def get_queryset(self):
        return Features.objects.all()
    

class ListAllSlideImageView(GenericsAllowAnyAPIView):
    serializer_class = SlideImageSerializer
    def get_queryset(self):
        return SlideImage.objects.all()