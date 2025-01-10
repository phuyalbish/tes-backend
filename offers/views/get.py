from rest_framework import filters, status
from rest_framework.response import Response
from offers.serializers import OfferSerializer, OfferDisplaySerializer
from offers.models import Offers, OfferDisplay
from core.permissions import  GenericsAllowAnyAPIView, AllowAnyAPIView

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
    

class OfferTrainingListView(GenericsAllowAnyAPIView):
    serializer_class = OfferSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Offers.training.all()
    

class OfferProductListView(GenericsAllowAnyAPIView):
    serializer_class = OfferSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Offers.product.all()


class OfferDisplayDetailView(AllowAnyAPIView):
    def get(self, request):
        try:
            data = OfferDisplay.objects.get()
            data = OfferDisplaySerializer(data).data
            return Response(data, status=status.HTTP_200_OK)
        except:
            return Response("No Data Found", status=status.HTTP_200_OK)

class OfferDisplayHomeDetailView(AllowAnyAPIView):
    def get(self, request):
        try:
            data = OfferDisplay.home.get()
            data = OfferDisplaySerializer(data).data

            return Response(data["display"], status=status.HTTP_200_OK)
        except:
            return Response(False, status=status.HTTP_200_OK)


class OfferDisplayProductDetailView(AllowAnyAPIView):
    def get(self, request):
        try:
            data = OfferDisplay.product.get()
            data = OfferDisplaySerializer(data).data
            return Response(data["display"], status=status.HTTP_200_OK)
        except:
            return Response(False, status=status.HTTP_200_OK)


class OfferDisplayTrainingDetailView(AllowAnyAPIView):
    def get(self, request):
        try:
            data = OfferDisplay.training.get()
            data = OfferDisplaySerializer(data).data
            return Response(data["display"], status=status.HTTP_200_OK)
        except:
            return Response(False, status=status.HTTP_200_OK)

