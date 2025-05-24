from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render
from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AllowAnyAPIView

# Create your views here.


def mailer(subject, message, to):
    send_mail(subject, message, settings.EMAIL_HOST_USER, [to])
    pass




class SendContactAcknowledgedMail(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        print(request.data)
        to = request.data["email"]
        return Response({"messge": "mail sent"}, status.HTTP_200_OK)



