from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from faqs.models import FAQ


class FAQDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, faq_id):
        try:
            faq = FAQ.objects.get(id=faq_id)
        except FAQ.DoesNotExist:
            return Response({"msg": "FAQ not found!"}, status=status.HTTP_404_NOT_FOUND)

        faq.delete()
        return Response({"msg": "FAQ deleted!"}, status=status.HTTP_204_NO_CONTENT)
