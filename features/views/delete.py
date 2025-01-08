from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

from features.models import Features
from features.serializers import FeatureSerializer
from core.permissions import  AuthenticatedAPIView

class DeleteFeatureView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    
    def delete(self, request, feature_id):
        try:
            features = Features.objects.get(id=feature_id)
        except Features.DoesNotExist:
            return Response({"msg": "Feature not found!"}, status=status.HTTP_404_NOT_FOUND)

        features.delete()
        return Response({"msg": "Feature deleted!"}, status=status.HTTP_204_NO_CONTENT)
