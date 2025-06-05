from rest_framework import filters
from rest_framework.response import Response
from django.http import FileResponse, Http404
from django.conf import settings
import os
from django.utils.text import slugify
from rest_framework.response import Response
from rest_framework import status

from django.views.decorators.csrf import csrf_exempt
from django.utils.encoding import smart_str

from certifications.models import Certifications
from certifications.serializers import CertificationSerializer
from core.permissions import (AllowAnyAPIView, GenericsAllowAnyAPIView,
                              GenericsAuthenticatedAPIView)


# class CertificationDetailView(AllowAnyAPIView):
#     def get(self, request, id):
#         try:
#             data = Certifications.objects.get(id=id)
#             serializer = CertificationSerializer(data, many=False)
#         except:
#             return Response({"detail": "No Certification Found"}, status=404)
#         return Response(serializer.data)



class CertificateDownloadView(AllowAnyAPIView):
    def get(self, _, filename, displayname):
        file_path = os.path.join(settings.MEDIA_ROOT, 'certification_images', filename)

        if not os.path.exists(file_path):
            raise Http404("Certificate not found")
        response = FileResponse(open(file_path, 'rb'), content_type='image/png')
        response['Content-Disposition'] = f'attachment; filename="{smart_str(displayname)}"'
        response['Access-Control-Allow-Origin'] = '*'
        return response



class CertificationDetailView(AllowAnyAPIView):

    def get(self, _, name, id):
        normalized_name = slugify(name)

        try:
            data = Certifications.objects.get(id=id)
            if slugify(data.student.name) != normalized_name:
                return Response({"detail": "No Certification Found"}, status=status.HTTP_404_NOT_FOUND)

            serializer = CertificationSerializer(data, many=False)
            return Response(serializer.data)

        except Certifications.DoesNotExist:
            return Response({"detail": "No Certification Found"}, status=status.HTTP_404_NOT_FOUND)




class CertificationListView(GenericsAllowAnyAPIView):
    serializer_class = CertificationSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Certifications.objects.all()
