from django.shortcuts import render
from django.core.mail import send_mail
from core.permissions import AllowAnyAPIView

from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

from django.conf import settings

# Create your views here.


    

class SendRegisterAcknowledgedMail(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        print("######################")
        print(request.data["email"])
        print("######################")
        to = request.data["email"]
        send_mail("TES Course Registration Completed. Please wait for the verification", "", settings.EMAIL_HOST_USER, [to])
        return Response({"messge": "mail sent"}, status.HTTP_200_OK)
    
    
class SendVerifiedAcknowledgedMail(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        print("######################")
        print(request.data["email"])
        print("######################")
        to = request.data["email"]
        send_mail("TES Course Registration Verified", "", settings.EMAIL_HOST_USER, [to])
        return Response("Mail sent to your Email", status.HTTP_200_OK)