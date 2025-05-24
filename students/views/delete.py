from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from students.models import Students


class StudentDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, student_id):
        try:
            student = Students.objects.get(id=student_id)
        except Students.DoesNotExist:
            return Response(
                {"msg": "Student not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        student.delete()
        return Response({"msg": "Student deleted!"}, status=status.HTTP_204_NO_CONTENT)
