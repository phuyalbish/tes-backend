from rest_framework import status
from rest_framework.response import Response
from products.models import Products, Categories, ProductImages
from products.serializers import ProductSpecifications, ProductImageSerializer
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


class ProductSpecificationDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def delete(self, request, product_specification_id):
        try:
            product_specification = ProductSpecifications.objects.get(id=product_specification_id)
        except ProductSpecifications.DoesNotExist:
            return Response({"msg": "Product Specification not found!"}, status=status.HTTP_404_NOT_FOUND)
        product_specification.delete()
        return Response({"msg": "Product Specification deleted!"}, status=status.HTTP_204_NO_CONTENT)
    

class ProductImageDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def delete(self, request, product_image_id):
        try:
            product_specification = ProductImages.objects.get(id=product_image_id)
        except ProductImages.DoesNotExist:
            return Response({"msg": "Product Image not found!"}, status=status.HTTP_404_NOT_FOUND)
        product_specification.delete()
        return Response({"msg": "Product Image deleted!"}, status=status.HTTP_204_NO_CONTENT)


class CategoryDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def delete(self, request, category_id):
        try:
            category = Categories.objects.get(id=category_id)
        except Categories.DoesNotExist:
            return Response({"msg": "Category not found!"}, status=status.HTTP_404_NOT_FOUND)

        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)