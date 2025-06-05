from rest_framework.response import Response
from django.http import FileResponse, Http404
from django.conf import settings
import os
from django.utils.encoding import smart_str

from certifications.models import Certifications
from certifications.serializers import CertificationSerializer
from core.permissions import (AllowAnyAPIView)




class CertificateDownloadView(AllowAnyAPIView):
    def get(self, request, filename, displayname):
        file_path = os.path.join(settings.MEDIA_ROOT, 'certification_images', filename)

        if not os.path.exists(file_path):
            raise Http404("Certificate not found")

        response = FileResponse(open(file_path, 'rb'), content_type='image/png')
        response['Content-Disposition'] = f'attachment; filename="{smart_str(displayname)}"'
        response['Access-Control-Allow-Origin'] = '*'
        return response



class CertificationDetailView(AllowAnyAPIView):
    def post(self, request):
        name = request.data.get('name')
        id = request.data.get('id')

        if not name or not id:
            return Response({"detail": "Missing name or id"}, status=400)

        try:
            data = Certifications.objects.get(
                id=id,
                student__name__iexact=name
            )
            serializer = CertificationSerializer(data, many=False)
            return Response(serializer.data)
        except Certifications.DoesNotExist:
            return Response({"detail": "No Certification Found"}, status=404)