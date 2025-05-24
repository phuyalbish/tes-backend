from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from certifications.models import Certifications
from core.permissions import AuthenticatedAPIView


class CertificationDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, id):
        try:
            certification = Certifications.objects.get(id=id)
        except Certifications.DoesNotExist:
            return Response(
                {"msg": "Certification not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        certification.delete()
        return Response(
            {"msg": "Certification deleted!"}, status=status.HTTP_204_NO_CONTENT
        )
