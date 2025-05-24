from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from students.models import Students
from students.serializers import StudentSerializer


class StudentUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, student_id):
        try:
            student = Students.objects.get(id=student_id)
        except Students.DoesNotExist:
            return Response(
                {"msg": "Student not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        request.data["modified_by"] = request.user.id
        serializer = StudentSerializer(
            instance=student, data=request.data, partial=True
        )

        try:
            Students.objects.exclude(id=request.data.id).get(name=request.data["name"])
            return Response(
                "Student name already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
