from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AllowAnyAPIView, AuthenticatedAPIView
from inquiry.serializers import InquirySerializer
from mail.views import mailer


class CreateInquiryView(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        serializer = InquirySerializer(data=request.data)
        if serializer.is_valid():
            mailer("TES Consultation Email Acknowledgement", "", request.data["email"])
            mailer("New Email",  request.data["name"], "mrvishope@gmail.com")
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
