from rest_framework import status
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from offers.models import Offers
from offers.serializers import OfferSerializer
from utils.generate_random_number import generate_random_with_timestamp


class OfferHomeView(AuthenticatedAPIView):
    def patch(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response(
                {"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {
            "modified_by": request.user.id,
            "shown_in_home_page": not offer.shown_in_home_page,
        }
        serializer = OfferSerializer(instance=offer, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OfferTrainingView(AuthenticatedAPIView):
    def patch(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response(
                {"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {
            "modified_by": request.user.id,
            "shown_in_training_page": not offer.shown_in_training_page,
        }
        serializer = OfferSerializer(instance=offer, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OfferProductView(AuthenticatedAPIView):
    def patch(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response(
                {"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {
            "modified_by": request.user.id,
            "shown_in_product_page": not offer.shown_in_product_page,
        }
        serializer = OfferSerializer(instance=offer, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OfferDisplayView(AuthenticatedAPIView):
    def patch(self, request, offer_id):
        try:
            offer = Offers.objects.get(id=offer_id)
        except Offers.DoesNotExist:
            return Response(
                {"msg": "Offer not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {
            "modified_by": request.user.id,
            "display_id": generate_random_with_timestamp(),
        }
        serializer = OfferSerializer(instance=offer, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
