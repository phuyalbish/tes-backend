from django.shortcuts import render
from django.core.mail import send_mail
from core.permissions import AllowAnyAPIView

from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

from django.conf import settings

# Create your views here.

def mailer(subject, message, to):
    send_mail(subject, message, settings.EMAIL_HOST_USER, [to])
    # send_mail("TES Consultation Email Acknowledgement", "", settings.EMAIL_HOST_USER, [to])
    pass

class SendContactAcknowledgedMail(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        print(request.data)
        to = request.data["email"]
        return Response({"messge": "mail sent"}, status.HTTP_200_OK)