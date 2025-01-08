from rest_framework import status
from rest_framework.response import Response
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  AuthenticatedAPIView

from faqs.serializers import FAQSerializer
from faqs.models import FAQ

class FAQUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request, faq_id):
        try:
            faq = FAQ.objects.get(id=faq_id)
        except FAQ.DoesNotExist:
            return Response({"msg": "FAQ not found!"}, status=status.HTTP_404_NOT_FOUND)

        request.data["modified_by"] = request.user.id
        serializer = FAQSerializer(instance=faq, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)