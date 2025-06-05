from rest_framework.response import Response
import requests
from django.http import HttpResponse, Http404
from django.utils.encoding import smart_str

from certifications.models import Certifications
from certifications.serializers import CertificationSerializer
from core.permissions import (AllowAnyAPIView)
from core.settings import CLOUDINARY_CLOUD_NAME

class CertificateDownloadView(AllowAnyAPIView):


    def get(self, _, filename, displayname):

        cloudinary_base_url = f"https://res.cloudinary.com/{CLOUDINARY_CLOUD_NAME}/image/upload"
        cloudinary_url = f"{cloudinary_base_url}/certifications/{filename}"
        try:
            response = requests.get(cloudinary_url, stream=True)
            if response.status_code != 200:
                raise Http404("Certificate not found")

            # Create an HTTP response with the content
            content_type = response.headers.get('Content-Type', 'application/octet-stream')
            resp = HttpResponse(response.content, content_type=content_type)
            resp['Content-Disposition'] = f'attachment; filename="{smart_str(displayname)}"'
            resp['Access-Control-Allow-Origin'] = '*'
            return resp
        except Exception as e:
            raise Http404("Error downloading certificate")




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