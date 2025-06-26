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
                f"""Hey {first_name}, Namaste 🙏

            Thank you for reaching out to us. We've received your inquiry regarding **{service}**, and we genuinely appreciate your interest.

            Our team will get in touch with you shortly to assist you further.

            Warm regards,  
            Dinesh  Bote
            Founder, Techno Electronic Solution
            """.strip(),
                f"""📥 New Inquiry Received

            Name: {name}  
            Email: {email}  
            Phone: {phone}  
            Service Interested: {service}  
            Message: {detail}
            """,
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
