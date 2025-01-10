from rest_framework import serializers
from .models import OfferDisplay, Offers

class OfferSerializer(serializers.ModelSerializer):
    class Meta:
        model = Offers
        fields = '__all__'

class OfferDisplaySerializer(serializers.ModelSerializer):
    class Meta:
        model = OfferDisplay
        fields = '__all__'
