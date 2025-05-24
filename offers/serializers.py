from rest_framework import serializers

from .models import Offers


class OfferSerializer(serializers.ModelSerializer):
    class Meta:
        model = Offers
        fields = "__all__"
