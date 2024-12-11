from rest_framework import status
from rest_framework.response import Response
from products.serializers import ProductSerializer, CategorySerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from users.models import Product, Category
from core.permissions import  AuthenticatedAPIView


class ProductDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request):
        try:
            product = Product.objects.get(id=request.data.id)
        except Product.DoesNotExist:
            return Response({"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(instance=product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.delete()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request):
        try:
            category = Category.objects.get(id=request.data.id)
        except Category.DoesNotExist:
            return Response({"msg": "Category not found!"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(instance=category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.delete()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)