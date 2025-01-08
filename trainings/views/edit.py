from rest_framework import status
from rest_framework.response import Response
from trainings.serializers import TrainingSerializer, TrainingImageSerializer, TrainingSyllabusSerializer

from trainings.models import Trainings, TrainingImages, TrainingSyllabus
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
    


class TrainingSyllabusUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, syllabus_id):
        try:
            # Fetch the TrainingSyllabus object by ID
            syllabus = TrainingSyllabus.objects.get(id=syllabus_id)
        except TrainingSyllabus.DoesNotExist:
            # Return a 404 if the syllabus is not found
            return Response({"msg": "Syllabus not found!"}, status=status.HTTP_404_NOT_FOUND)
        
        # Check for duplicate title under the same training
        try:
            duplicate_syllabus = TrainingSyllabus.objects.exclude(id=syllabus_id).get(
                title=request.data.get('title'), 
                training=syllabus.training
            )
            return Response({"msg": "Syllabus with this title already exists."}, status=status.HTTP_400_BAD_REQUEST)
        except TrainingSyllabus.DoesNotExist:
            pass
        
        # Partially update the syllabus
        serializer = TrainingSyllabusSerializer(instance=syllabus, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)