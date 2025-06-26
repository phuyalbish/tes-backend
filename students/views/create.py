from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from mail.views import consultation_message_received_mail

from core.permissions import AllowAnyAPIView, AuthenticatedAPIView
from mail.views import mailer
from students.models import Students
from students.serializers import StudentSerializer


class StudentCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        try:
            Students.objects.get(
                email=request.data["email"], phone=request.data["phone"]
            )
            return Response("Email  already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            try:
                Students.objects.get(phone=request.data["phone"])
                return Response(
                    "Phone number already used.", status=status.HTTP_400_BAD_REQUEST
                )
            except:
                serializer = StudentSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                else:
                    return Response(serializer.errors, status=422)


class StudentCreateRegisterView(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        try:
            Students.objects.get(email=request.data["email"])
            return Response("Email  already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            try:
                Students.objects.get(phone=request.data["phone"])
                return Response(
                    "Phone number already used.", status=status.HTTP_400_BAD_REQUEST
                )
            except:
                request.data["is_verified"] = False
                request.data["is_hidden"] = True
                request.data["testimonial_heading"] = ""
                request.data["testimonial_body"] = ""
                request.data["qualifications_or_education"] = ""
                request.data["testimonial_body"] = ""
                serializer = StudentSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    name = serializer.data.get("name", "")
                    first_name = name.strip().split(" ")[0]
                    email = serializer.data.get("email", "")
                    phone = serializer.data.get("phone", "")
                    consultation_message_received_mail(
                            email,
                            f"""
        Hey {first_name}, Namaste,
        Thank you for reaching out. We truly value your interest and will be in touch with you very shortly.
        """.strip(),
                            f"New Student Enrolled,\n\nName: {name}\nEmail: {email}\nPhone: {phone}",
                        )
                    return Response("Registered Successfully")
                else:
                    return Response(serializer.errors, status=422)
