from rest_framework import filters
from rest_framework.response import Response
from offers.serializers import OfferSerializer
from offers.models import Offers
from core.permissions import  GenericsAllowAnyAPIView, AllowAnyAPIView, GenericsAuthenticatedAPIView

class OfferDetailView(AllowAnyAPIView):
    def get(self, request, offer_id):
        try:
            data = Offers.objects.get(pk=offer_id)
            serializer = OfferSerializer(data, many=False)
        except:
            return Response({"detail" : "No Offer Found"}, status=404)
        return Response(serializer.data)

class OfferAllListView(GenericsAllowAnyAPIView):
    serializer_class = OfferSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Offers.objects.all()
    
          
class OfferHomeListView(GenericsAllowAnyAPIView):
    serializer_class = OfferSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Offers.home.all()
    

class OfferTrainingListView(GenericsAuthenticatedAPIView):
    serializer_class = OfferSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Offers.training.all()
    

class OfferProductListView(GenericsAuthenticatedAPIView):
    serializer_class = OfferSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Offers.product.all()
