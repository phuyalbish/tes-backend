from rest_framework import status
from rest_framework.response import Response
from trainings.serializers import TrainingSerializer, TrainingImageSerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from trainings.models import Trainings, TrainingImages
from core.permissions import  AuthenticatedAPIView

class TrainingCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Trainings.objects.get(name=request.data['name'])
            return Response("Training name already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = TrainingSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
            
class TrainingImageCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request, training_image_id):
        try:
            TrainingImages.objects.get(caption=request.data['caption'], training=training_image_id)
            return Response("Training Image already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["training"] = training_image_id
            serializer = TrainingImageSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)