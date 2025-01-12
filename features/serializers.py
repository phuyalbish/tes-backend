from rest_framework import serializers
from .models import Features, SlideImage

class FeatureSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Features
        fields = "__all__"


class SlideImageSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = SlideImage
        fields = "__all__"