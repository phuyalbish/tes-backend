from rest_framework import status
from rest_framework.response import Response
from users.serializers import UserSerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from users.models import Users
from core.permissions import  AdminAPIView, SuperAdminAPIView

class StaffCreateView(AdminAPIView):
    def post(self, request):
        try:
            Users.objects.get(email=request.data['email'])
            return Response("Email already used", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = UserSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
            

class AdminCreateView(SuperAdminAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Users.objects.get(email=request.data['email'])
            return Response("Email already used", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            request.data['is_admin'] = True
            serializer = UserSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
