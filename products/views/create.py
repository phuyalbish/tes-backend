from rest_framework import status
from rest_framework.response import Response
from products.serializers import ProductSerializer, CategorySerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from products.models import Products, Categories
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
            
class ProductSpecsCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)
    def post(self, request, product_id):
        try:
            Products.objects.get(name=request.data['name'], product=product_id )
            return Response("Product Spec heading already used.", status=status.HTTP_400_BAD_REQUEST)
        except:
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = ProductSerializer(data=request.data)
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
            request.data["created_by"] = request.user.id
            request.data["modified_by"] = request.user.id
            serializer = CategorySerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=422)
