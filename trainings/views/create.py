from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from trainings.models import (TrainingFAQ, TrainingImages, Trainings,
                              TrainingSyllabus)
from trainings.serializers import (TrainingFAQSerializer,
                                   TrainingImageSerializer, TrainingSerializer,
                                   TrainingSyllabusSerializer)


class TrainingCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        try:
            Trainings.objects.get(name=request.data["name"])
            return Response(
                "Training name already used.", status=status.HTTP_400_BAD_REQUEST
            )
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
            TrainingImages.objects.get(
                caption=request.data["caption"], training=training_image_id
            )
            return Response(
                "Training Image already used.", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            request.data["training"] = training_image_id
            serializer = TrainingImageSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)


class TrainingFAQCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request, training_id):
        try:
            TrainingFAQ.objects.get(
                caption=request.data["caption"], training=training_id
            )
            return Response(
                "Training FAQ already used.", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            request.data["training"] = training_id
            serializer = TrainingFAQSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)


class TrainingSyllabusCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request, training_id):
        if not training_id:
            return Response(
                {"detail": "Training ID cannot be null."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            training = Trainings.objects.get(id=training_id)
        except Trainings.DoesNotExist:
            return Response(
                {"detail": "Training not found."}, status=status.HTTP_404_NOT_FOUND
            )
        request.data["training"] = training.id
        parent_id = request.data.get("parent")
        if parent_id:
            try:
                parent_syllabus = TrainingSyllabus.objects.get(pk=parent_id)
                request.data["parent"] = parent_syllabus.id
            except TrainingSyllabus.DoesNotExist:
                return Response(
                    {"detail": "Parent syllabus not found."},
                    status=status.HTTP_404_NOT_FOUND,
                )

        # Create a new syllabus using the provided data
        serializer = TrainingSyllabusSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(
                serializer.errors, status=status.HTTP_422_UNPROCESSABLE_ENTITY
            )
