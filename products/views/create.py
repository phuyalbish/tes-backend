from rest_framework import status
from rest_framework.response import Response
from products.serializers import ProductSerializer, CategorySerializer, ProductSpecificationSerializer, ProductImageSerializer, BrandSerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from products.models import Products, Categories, ProductSpecifications, ProductImages, Brands
from core.permissions import  AuthenticatedAPIView

class ProductCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Products.objects.get(name=request.data['name'])
            return Response("Product name already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = ProductSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
            
class ProductSpecificationCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request, product_id):
        try:
            ProductSpecifications.objects.get(name=request.data['name'], product=product_id )
            return Response("Product Spec heading already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["product"] = product_id
            serializer = ProductSpecificationSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)

class ProductImageCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request, product_image_id):
        try:
            ProductImages.objects.get(caption=request.data['caption'], product=product_image_id)
            return Response("Product Image already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["product"] = product_image_id
            serializer = ProductImageSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
            

class CategoryCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Categories.objects.get(name=request.data['name'])
            return Response("Category name already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            serializer = CategorySerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)

            

class BrandCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request):
        try:
            Brands.objects.get(name=request.data['name'])
            return Response("Brand name already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            serializer = BrandSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
