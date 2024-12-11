from rest_framework import filters
from rest_framework.response import Response
from products.serializers import ProductSerializer, CategorySerializer
from products.models import Products, Categories
from core.permissions import  GenericsAllowAnyAPIView, AllowAnyAPIView, GenericsAuthenticatedAPIView

class ProductDetailView(AllowAnyAPIView):
    def get(self, request, product_id):
        try:
            data = Products.objects.get(pk=product_id)
            serializer = ProductSerializer(data, many=False)
        except:
            return Response({"detail" : "No Product Found"}, status=404)
        return Response(serializer.data)
          
class ProductAllListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Products.objects.all()
    
          
class ProductShownListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Products.shown.all()
    

class ProductHiddenListView(GenericsAuthenticatedAPIView):
    serializer_class = ProductSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Products.hidden.all()
    

class CategoryDetailView(AllowAnyAPIView):
    def get(self, request, category_id):
        try:
            data = Categories.objects.get(pk=category_id)
            serializer = CategorySerializer(data, many=False)
        except:
            return Response({"detail" : "No Category Found"}, status=404)
        return Response(serializer.data)
          
class CategoryAllListView(GenericsAllowAnyAPIView):
    serializer_class = CategorySerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Categories.objects.all()
    