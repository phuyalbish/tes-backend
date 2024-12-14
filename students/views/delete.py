from rest_framework import status
from rest_framework.response import Response
from students.models import Students
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  AuthenticatedAPIView


class StudentDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def delete(self, request, student_id):
        try:
            student = Students.objects.get(id=student_id)
        except Students.DoesNotExist:
            return Response({"msg": "Student not found!"}, status=status.HTTP_404_NOT_FOUND)

        student.delete()
        return Response({"msg": "Student deleted!"}, status=status.HTTP_204_NO_CONTENT)
