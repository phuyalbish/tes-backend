from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from faqs.serializers import FAQSerializer


class FAQCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        try:
            serializer = FAQSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except:
            return Response(
                "error", status=status.status.HTTP_500_INTERNAL_SERVER_ERROR
            )
