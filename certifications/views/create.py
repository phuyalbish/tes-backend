from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from certifications.models import Certifications
from certifications.serializers import CertificationSerializer
from core.permissions import AuthenticatedAPIView


class CertificationCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        try:
            Certifications.objects.get(heading=request.data["heading"])
            return Response(
                "Certification name already used.", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = CertificationSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
