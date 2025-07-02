from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from mail.views import consultation_message_received_mail
from core.settings.base import TES_SECRET_KEY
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
        print("It is triggering this code")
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
                serializer = StudentSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    name = serializer.data.get("name", "")
                    first_name = name.strip().split(" ")[0]
                    email = serializer.data.get("email", "")
                    phone = serializer.data.get("phone", "")
                consultation_message_received_mail(
                    email,
                    f"""Hey {first_name}, Namaste 🙏

Thank you for reaching out to us. We've received your form, and we truly appreciate your interest. One of our team members will be in touch with you very shortly.

Warm regards,  
Dinesh  Bote
Founder, Techno Electronic Solution
""".strip(),
                    f"""📥 New Student Form Submitted

Name: {name}  
Email: {email}  
Phone: {phone}
""",
                )
                return Response("Registered Successfully")




class StudentRegisterView(AllowAnyAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        if request.data["secretkey"] == TES_SECRET_KEY:     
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
                    serializer = StudentSerializer(data=request.data)
                    if serializer.is_valid():
                        serializer.save()
                        name = serializer.data.get("name", "")
                        first_name = name.strip().split(" ")[0]
                        email = serializer.data.get("email", "")
                        phone = serializer.data.get("phone", "")
                    consultation_message_received_mail(
                        email,
                        f"""Hey {first_name}, Namaste 🙏

    Thank you for reaching out to us. We've received your form, and we truly appreciate your interest. One of our team members will be in touch with you very shortly.

    Warm regards,  
    Dinesh  Bote
    Founder, Techno Electronic Solution
    """.strip(),
                        f"""📥 New Student Form Submitted

    Name: {name}  
    Email: {email}  
    Phone: {phone}
    """,
                    )
                    return Response("Registered Successfully")
        else:
             return Response(
                        "SECRET KEY UNRECOGNIZED!", status=status.HTTP_400_BAD_REQUEST
                    )
