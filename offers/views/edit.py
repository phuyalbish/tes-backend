from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from offers.models import Offers
from offers.serializers import OfferSerializer


class OfferUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response(
                {"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        request.data["modified_by"] = request.user.id
        serializer = OfferSerializer(instance=offer, data=request.data, partial=True)

        try:
            Offers.objects.exclude(id=request.data.id).get(
                heading=request.data["heading"]
            )
            return Response(
                "Offer name already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
