from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  GenericsAllowAnyAPIView

from features.serializers import FeatureSerializer
from features.models import Features


class ListAllFeatureView(GenericsAllowAnyAPIView):
    serializer_class = FeatureSerializer
    def get_queryset(self):
        return Features.objects.all()