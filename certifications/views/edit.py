from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from certifications.models import Certifications
from certifications.serializers import CertificationSerializer
from core.permissions import AuthenticatedAPIView


class CertificationUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, id):
        try:
            certification = Certifications.objects.get(id=id)
        except Certifications.DoesNotExist:
            return Response(
                {"msg": "Certification not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        request.data["modified_by"] = request.user.id
        serializer = CertificationSerializer(
            instance=certification, data=request.data, partial=True
        )

        try:
            Certifications.objects.exclude(id=request.data.id).get(
                heading=request.data["heading"]
            )
            return Response(
                "Certification name already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
