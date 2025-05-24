from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from offers.models import Offers


class OfferDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response(
                {"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        offer.delete()
        return Response({"msg": "Offer deleted!"}, status=status.HTTP_204_NO_CONTENT)
