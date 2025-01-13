from rest_framework import status
from rest_framework.response import Response
from inquiry.serializers import InquirySerializer
from core.permissions import GenericsAllowAnyAPIView
from inquiry.models import Inquiry

class ListAllInquiryView(GenericsAllowAnyAPIView):
        serializer_class = InquirySerializer

        def get_queryset(self):
            return Inquiry.objects.all()