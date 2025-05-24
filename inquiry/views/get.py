from rest_framework import status
from rest_framework.response import Response

from core.permissions import GenericsAllowAnyAPIView
from inquiry.models import Inquiry
from inquiry.serializers import InquirySerializer


class ListAllInquiryView(GenericsAllowAnyAPIView):
    serializer_class = InquirySerializer

    def get_queryset(self):
        return Inquiry.objects.all()
