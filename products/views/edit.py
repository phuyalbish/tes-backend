from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from products.models import (Brands, Categories, ProductImages, Products,
                             ProductSpecifications)
from products.serializers import (BrandSerializer, CategorySerializer,
                                  ProductImageSerializer, ProductSerializer,
                                  ProductSpecificationSerializer)


class ProductUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, product_id):
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response(
                {"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        request.data["modified_by"] = request.user.id
        serializer = ProductSerializer(
            instance=product, data=request.data, partial=True
        )

        try:
            Products.objects.exclude(id=request.data.id).get(name=request.data["name"])
            return Response(
                "Product name already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductSalesIncreaseView(AuthenticatedAPIView):
    def patch(self, request, product_id):
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response(
                {"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        data = {"modified_by": request.user.id, "sales": product.sales + 1}
        serializer = ProductSerializer(instance=product, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductSalesDecreaseView(AuthenticatedAPIView):
    def patch(self, request, product_id):
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response(
                {"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        if product.sales > 0:
            data = {"modified_by": request.user.id, "sales": product.sales - 1}
            serializer = ProductSerializer(instance=product, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"msg": "Product has 0 sales"}, status=status.HTTP_200_OK)


class ProductSpecificationUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, product_specification_id):
        try:
            product_specification = ProductSpecifications.objects.get(
                id=product_specification_id
            )
        except ProductSpecifications.DoesNotExist:
            return Response(
                {"msg": "Product Specification not found!"},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = ProductSpecificationSerializer(
            instance=product_specification, data=request.data, partial=True
        )
        try:
            Products.objects.exclude(id=request.data.id).get(name=request.data["name"])
            return Response(
                "Product Specification heading already used",
                status=status.HTTP_400_BAD_REQUEST,
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductImageUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, product_image_id):
        try:
            product_specification = ProductImages.objects.get(id=product_image_id)
        except ProductImages.DoesNotExist:
            return Response(
                {"msg": "Product Image not found!"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductImageSerializer(
            instance=product_specification, data=request.data, partial=True
        )
        try:
            Products.objects.exclude(id=request.data.id).get(
                caption=request.data["caption"]
            )
            return Response(
                "Product Image already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, category_id):
        try:
            category = Categories.objects.get(id=category_id)
        except Categories.DoesNotExist:
            return Response(
                {"msg": "Category not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        request.data["modified_by"] = request.user.id
        serializer = CategorySerializer(
            instance=category, data=request.data, partial=True
        )

        try:
            Categories.objects.exclude(id=request.data.id).get(
                name=request.data["name"]
            )
            return Response(
                "Category name already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BrandUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, brand_id):
        try:
            brand = Brands.objects.get(id=brand_id)
        except Brands.DoesNotExist:
            return Response(
                {"msg": "Brand not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        request.data["modified_by"] = request.user.id
        serializer = BrandSerializer(instance=brand, data=request.data, partial=True)

        try:
            Brands.objects.exclude(id=request.data.id).get(name=request.data["name"])
            return Response(
                "Brand name already used", status=status.HTTP_400_BAD_REQUEST
            )
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
