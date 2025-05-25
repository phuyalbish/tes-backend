from rest_framework import filters
from rest_framework.response import Response

from certifications.models import Certifications
from certifications.serializers import CertificationSerializer
from core.permissions import (AllowAnyAPIView, GenericsAllowAnyAPIView,
                              GenericsAuthenticatedAPIView)


# class CertificationDetailView(AllowAnyAPIView):
#     def get(self, request, certificate_id):
#         try:
#             data = Certifications.objects.get(certificate_id=certificate_id)
#             serializer = CertificationSerializer(data, many=False)
#         except:
#             return Response({"detail": "No Certification Found"}, status=404)
#         return Response(serializer.data)



class CertificationDetailView(AllowAnyAPIView):
    def get(self, request, name, certificate_id):
        try:
            data = Certifications.objects.get(
                certificate_id=certificate_id,
                student__name__iexact=name
            )
            serializer = CertificationSerializer(data, many=False)
            return Response(serializer.data)
        except Certifications.DoesNotExist:
            return Response({"detail": "No Certification Found"}, status=404)

class CertificationListView(GenericsAllowAnyAPIView):
    serializer_class = CertificationSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Certifications.objects.all()
