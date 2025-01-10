from rest_framework import status
from rest_framework.response import Response
from offers.serializers import OfferSerializer, OfferDisplaySerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from offers.models import Offers, OfferDisplay
from core.permissions import  AuthenticatedAPIView, AllowAnyAPIView

class OfferCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Offers.objects.get(heading=request.data['heading'])
            return Response("Offer name already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = OfferSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
            



class OfferDisplayCreateUpdateView(AuthenticatedAPIView): 
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request):
        try:
            basics_instance = OfferDisplay.objects.get(id=1)
            serializer = OfferDisplaySerializer(basics_instance, data=request.data, partial=True)
        except OfferDisplay.DoesNotExist:
            serializer = OfferDisplaySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_422_UNPROCESSABLE_ENTITY)