from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from inquiry.serializers import InquirySerializer

from core.permissions import AllowAnyAPIView, AuthenticatedAPIView
from mail.views import mailer

class CreateInquiryView(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    
    def post(self, request):
        serializer = InquirySerializer(data=request.data)
        if serializer.is_valid():
            mailer("TES Consultation Email Acknowledgement", "", request.data["email"])
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
          