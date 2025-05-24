from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import (AllowAnyAPIView, GenericsAllowAnyAPIView,
                              GenericsAuthenticatedAPIView)
from faqs.models import FAQ
from faqs.serializers import FAQSerializer


class FAQAllListView(GenericsAllowAnyAPIView):
    serializer_class = FAQSerializer

    def get_queryset(self):
        return FAQ.objects.all()
