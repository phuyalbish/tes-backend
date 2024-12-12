from rest_framework import status
from rest_framework.response import Response
from products.serializers import ProductSerializer, CategorySerializer
from products.models import Products, Categories
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from core.permissions import  AuthenticatedAPIView


class ProductDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def delete(self, request, product_id):
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response({"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND)

        product.delete()
        return Response({"msg": "Product deleted!"}, status=status.HTTP_204_NO_CONTENT)


class CategoryDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def delete(self, request, category_id):
        try:
            category = Categories.objects.get(id=category_id)
        except Categories.DoesNotExist:
            return Response({"msg": "Category not found!"}, status=status.HTTP_404_NOT_FOUND)

        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)