from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from mail.views import consultation_message_received_mail
from core.permissions import AllowAnyAPIView
from inquiry.serializers import InquirySerializer


class CreateInquiryView(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        serializer = InquirySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            name = serializer.data.get("name", "")
            first_name = name.strip().split(" ")[0]
            email = serializer.data.get("email", "")
            phone = serializer.data.get("phone", "")
            service = serializer.data.get("service", "")
            detail = serializer.data.get("project_detail", "")
            consultation_message_received_mail(
                    email,
                    f"""
Hey {first_name}, Namaste,
Thank you for reaching out. We truly value your interest and will be in touch with you very shortly.
""".strip(),
                    f"New Inquiry,\n\nName: {name}\nEmail: {email}\nPhone: {phone}\nService: {service}\n\nMessage: {detail}",
                )
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
