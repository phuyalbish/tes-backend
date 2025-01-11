from django.shortcuts import render
from core.permissions import AllowAnyAPIView

# Create your views here.
class SendContactAcknowledgedMail(AllowAnyAPIView):
    def post(self, request):
        pass