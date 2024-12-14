from rest_framework import status
from rest_framework.response import Response
from trainings.serializers import TrainingSerializer, TrainingImageSerializer

from trainings.models import Trainings, TrainingImages
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  AuthenticatedAPIView


class TrainingUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request, training_id):
        try:
            training = Trainings.objects.get(id=training_id)
        except Trainings.DoesNotExist:
            return Response({"msg": "Training not found!"}, status=status.HTTP_404_NOT_FOUND)
        
        request.data["modified_by"] = request.user.id
        serializer = TrainingSerializer(instance=training, data=request.data, partial=True)
    
        try:
            Trainings.objects.exclude(id=request.data.id).get(name=request.data['name'])
            return Response("Training name already used", status=status.HTTP_400_BAD_REQUEST)
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


class TrainingImageUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request, training_image_id):
        try:
            training_specification = TrainingImages.objects.get(id=training_image_id)
        except TrainingImages.DoesNotExist:
            return Response({"msg": "Training Image not found!"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TrainingImageSerializer(instance=training_specification, data=request.data, partial=True)
        try:
            Trainings.objects.exclude(id=request.data.id).get(caption=request.data['caption'])
            return Response("Training Image already used", status=status.HTTP_400_BAD_REQUEST)
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    