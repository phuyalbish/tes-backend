from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  GenericsAllowAnyAPIView, AllowAnyAPIView, GenericsAuthenticatedAPIView
from faqs.models import FAQ

from faqs.serializers import FAQSerializer

class FAQAllListView(GenericsAllowAnyAPIView):
    serializer_class = FAQSerializer

    def get_queryset(self):
        return FAQ.objects.all()