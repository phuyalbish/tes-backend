from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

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
                request.data["created_by"] = request.user.id
                request.data["modified_by"] = request.user.id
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
                request.data["bio"] = ""
                request.data["education"] = ""
                request.data["qualifications"] = ""
                request.data["testimonial_body"] = ""

                request.data["created_by"] = request.user.id
                request.data["modified_by"] = request.user.id
                serializer = StudentSerializer(data=request.data)
                if serializer.is_valid():

                    mailer(
                        "TES Course Registration Completed.",
                        "Please wait for the verification",
                        request.data["email"],
                    )
                    serializer.save()
                    return Response("Registered Successfully")
                else:
                    return Response(serializer.errors, status=422)
