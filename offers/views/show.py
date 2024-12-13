from rest_framework import status
from rest_framework.response import Response
from offers.serializers import OfferSerializer
from offers.models import Offers
from core.permissions import  AuthenticatedAPIView



class OfferShowView(AuthenticatedAPIView):
    def patch(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response({"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND)
        data = {
            "modified_by" :request.user.id,
            "is_hidden": False
        }
        serializer = OfferSerializer(instance=offer, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)