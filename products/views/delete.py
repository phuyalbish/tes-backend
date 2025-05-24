from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from products.models import (Brands, Categories, ProductImages, Products,
                             ProductSpecifications)


class ProductDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, product_id):
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response(
                {"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        product.delete()
        return Response({"msg": "Product deleted!"}, status=status.HTTP_204_NO_CONTENT)


class ProductSpecificationDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, product_specification_id):
        try:
            product_specification = ProductSpecifications.objects.get(
                id=product_specification_id
            )
        except ProductSpecifications.DoesNotExist:
            return Response(
                {"msg": "Product Specification not found!"},
                status=status.HTTP_404_NOT_FOUND,
            )
        product_specification.delete()
        return Response(
            {"msg": "Product Specification deleted!"}, status=status.HTTP_204_NO_CONTENT
        )


class ProductImageDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, product_image_id):
        try:
            product_specification = ProductImages.objects.get(id=product_image_id)
        except ProductImages.DoesNotExist:
            return Response(
                {"msg": "Product Image not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        product_specification.delete()
        return Response(
            {"msg": "Product Image deleted!"}, status=status.HTTP_204_NO_CONTENT
        )


class CategoryDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, category_id):
        try:
            category = Categories.objects.get(id=category_id)
        except Categories.DoesNotExist:
            return Response(
                {"msg": "Category not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        category.delete()
        return Response({"msg": "Category Deleted"}, status=status.HTTP_204_NO_CONTENT)


class BrandDeleteView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, brand_id):
        try:
            brand = Brands.objects.get(id=brand_id)
        except Brands.DoesNotExist:
            return Response(
                {"msg": "Brand not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        brand.delete()
        return Response({"msg": "Brand Deleted"}, status=status.HTTP_204_NO_CONTENT)
