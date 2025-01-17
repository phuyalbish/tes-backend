from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

from features.serializers import FeatureSerializer, SlideImageSerializer, SlideProductImageSerializer
from core.permissions import  AuthenticatedAPIView

class CreateFeatureView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        request.data["created_by"] = request.user.id
        request.data["modified_by"] = request.user.id
        serializer = FeatureSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            

class CreateSlideImageView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        request.data["created_by"] = request.user.id
        serializer = SlideImageSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

class CreateSlideProductImageView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        request.data["created_by"] = request.user.id
        serializer = SlideProductImageSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)