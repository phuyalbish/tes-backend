from rest_framework import status
from rest_framework.response import Response
from products.serializers import ProductSerializer
from products.models import Products
from core.permissions import  AuthenticatedAPIView



class ProductShowView(AuthenticatedAPIView):
    def patch(self, request, product_id):
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return Response({"msg": "Product not found!"}, status=status.HTTP_404_NOT_FOUND)
        data = {
            "modified_by" :request.user.id,
            "is_hidden": False
        }
        serializer = ProductSerializer(instance=product, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)