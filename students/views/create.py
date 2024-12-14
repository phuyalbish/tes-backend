from rest_framework import status
from rest_framework.response import Response
from students.serializers import StudentSerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from students.models import Students
from core.permissions import  AuthenticatedAPIView

class StudentCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Students.objects.get(name=request.data['name'])
            return Response("Student name already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = StudentSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
            