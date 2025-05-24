from rest_framework import status
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from mail.views import mailer
from students.models import Students
from students.serializers import StudentSerializer


class StudentShowView(AuthenticatedAPIView):
    def patch(self, request, student_id):
        try:
            student = Students.objects.get(id=student_id)
        except Students.DoesNotExist:
            return Response(
                {"msg": "Student not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {"modified_by": request.user.id, "is_hidden": False}
        serializer = StudentSerializer(instance=student, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentVerificationView(AuthenticatedAPIView):
    def patch(self, request, student_id):
        try:
            student = Students.objects.get(id=student_id)
        except Students.DoesNotExist:
            return Response(
                {"msg": "Student not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {"modified_by": request.user.id, "is_verified": True}
        serializer = StudentSerializer(instance=student, data=data, partial=True)
        if serializer.is_valid():

            mailer(
                "TES Course Registration Verified",
                "Thank You for the verification",
                student["email"],
            )
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
