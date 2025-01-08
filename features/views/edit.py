from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  AuthenticatedAPIView

from features.serializers import FeatureSerializer
from features.models import Features

class UpdateFeatureView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request, feature_id):
        try:
            feature = Features.objects.get(id=feature_id)
        except Features.DoesNotExist:
            return Response({"msg": "Feature not found!"}, status=status.HTTP_404_NOT_FOUND)
        
        request.data["modified_by"] = request.user.id
        serializer = FeatureSerializer(instance=feature, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)