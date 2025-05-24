from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from inquiry.models import Inquiry


class DeleteInquiryView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, inquiry_id):
        try:
            inquiry = Inquiry.objects.get(id=inquiry_id)
        except Inquiry.DoesNotExist:
            return Response(
                {"msg": "Inquiry not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        inquiry.delete()
        return Response({"msg": "Inquiry deleted!"}, status=status.HTTP_204_NO_CONTENT)
