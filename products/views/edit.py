from rest_framework import status
from rest_framework.response import Response
from users.serializers import ProductSerializer, CategorySerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from product.models import Product, Category
from core.permissions import  AuthenticatedAPIView


class ProductUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request):
        try:
            product = Product.objects.get(id=request.data.id)
        except Product.DoesNotExist:
            return Response({"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND)
        
        request.data["modified_by"] = request.user.id
        serializer = ProductSerializer(instance=product, data=request.data, partial=True)
    
        try:
            Product.objects.exclude(id=request.data.id).get(name=request.data['name'])
            return Response("Product name already used", status=status.HTTP_400_BAD_REQUEST)
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class CategoryUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def patch(self, request):
        try:
            category = Category.objects.get(id=request.data.id)
        except Category.DoesNotExist:
            return Response({"msg": "Category not found!"}, status=status.HTTP_404_NOT_FOUND)
        
        request.data["modified_by"] = request.user.id
        serializer = CategorySerializer(instance=category, data=request.data, partial=True)
    
        try:
            Category.objects.exclude(id=request.data.id).get(name=request.data['name'])
            return Response("Category name already used", status=status.HTTP_400_BAD_REQUEST)
        except:
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)