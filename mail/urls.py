from django.urls import path
from .views import SendContactAcknowledgedMail

urlpatterns = [
    path('contact-acknowledged/', SendContactAcknowledgedMail.as_view(), name="contact"),
]