from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from trainings.models import (TrainingFAQ, TrainingImages, Trainings,
                              TrainingSyllabus)


class TrainingDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, training_id):
        try:
            Training = Trainings.objects.get(id=training_id)
        except Trainings.DoesNotExist:
            return Response(
                {"msg": "Training not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        Training.delete()
        return Response({"msg": "Training deleted!"}, status=status.HTTP_204_NO_CONTENT)


class TrainingImageDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, training_image_id):
        try:
            training_specification = TrainingImages.objects.get(id=training_image_id)
        except TrainingImages.DoesNotExist:
            return Response(
                {"msg": "Training Image not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        training_specification.delete()
        return Response(
            {"msg": "Training Image deleted!"}, status=status.HTTP_204_NO_CONTENT
        )


class TrainingFAQDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, training_faq_id):
        try:
            training_specification = TrainingFAQ.objects.get(id=training_faq_id)
        except TrainingFAQ.DoesNotExist:
            return Response(
                {"msg": "Training FAQ not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        training_specification.delete()
        return Response(
            {"msg": "Training FAQ deleted!"}, status=status.HTTP_204_NO_CONTENT
        )


class TrainingSyllabusDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, syllabus_id):
        try:
            syllabus = TrainingSyllabus.objects.get(id=syllabus_id)
        except TrainingSyllabus.DoesNotExist:
            # Return a 404 if the syllabus is not found
            return Response(
                {"msg": "Syllabus not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        # Delete the syllabus
        syllabus.delete()
        return Response({"msg": "Syllabus deleted!"}, status=status.HTTP_204_NO_CONTENT)
