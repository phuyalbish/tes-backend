from rest_framework import status

from core.permissions import GenericsAllowAnyAPIView
from features.models import Features, SlideImage, SlideProductImage
from features.serializers import (FeatureSerializer, SlideImageSerializer,
                                  SlideProductImageSerializer)


class ListAllFeatureView(GenericsAllowAnyAPIView):
    serializer_class = FeatureSerializer

    def get_queryset(self):
        return Features.objects.all()


class ListAllSlideImageView(GenericsAllowAnyAPIView):
    serializer_class = SlideImageSerializer

    def get_queryset(self):
        return SlideImage.objects.all()


class ListAllSlideProductImageView(GenericsAllowAnyAPIView):
    serializer_class = SlideProductImageSerializer

    def get_queryset(self):
        return SlideProductImage.objects.all()
