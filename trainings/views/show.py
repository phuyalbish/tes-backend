from rest_framework import status
from rest_framework.response import Response
from trainings.serializers import TrainingSerializer
from trainings.models import Trainings
from core.permissions import  AuthenticatedAPIView



class TrainingShowView(AuthenticatedAPIView):
    def patch(self, request, training_id):
        try:
            training = Trainings.objects.get(id=training_id)
        except Trainings.DoesNotExist:
            return Response({"msg": "Training not found!"}, status=status.HTTP_404_NOT_FOUND)
        data = {
            "modified_by" :request.user.id,
            "is_hidden": False
        }
        serializer = TrainingSerializer(instance=training, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)