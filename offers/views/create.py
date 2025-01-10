from rest_framework import status
from rest_framework.response import Response
from offers.serializers import OfferSerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from offers.models import Offers
from core.permissions import  AuthenticatedAPIView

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
            

