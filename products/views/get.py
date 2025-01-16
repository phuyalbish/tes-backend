from rest_framework import filters
from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from django.db.models import Count

from django.db.models import Q
from products.serializers import ProductSerializer, CategorySerializer, ProductSpecificationSerializer, ProductImageSerializer,  BrandSerializer
from products.models import Products, Categories, ProductSpecifications, ProductImages, Brands
from core.permissions import  GenericsAllowAnyAPIView, AllowAnyAPIView, GenericsAuthenticatedAPIView

class ProductDetailView(AllowAnyAPIView):
    def get(self, request, product_slug):
        try:
            data = Products.objects.get(slug=product_slug)
            serializer = ProductSerializer(data, many=False)
        except:
            return Response({"detail" : "No Product Found"}, status=404)
        return Response(serializer.data)

class ProductSpecificationListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSpecificationSerializer

    def get_queryset(self):
        product_slug = self.kwargs.get('product_slug')
        try:
            # Fetch the product object by slug
            search_product = Products.objects.get(slug=product_slug)
        except Products.DoesNotExist:
            raise NotFound({"detail": "No Product Specification Found"})
        
        return ProductSpecifications.objects.filter(product=search_product.id)


class ProductImageListView(GenericsAllowAnyAPIView):
    serializer_class = ProductImageSerializer

    def get_queryset(self):
        product_slug = self.kwargs.get('product_slug')
        try:
            search_product = Products.objects.get(slug=product_slug)
        except Products.DoesNotExist:
            raise NotFound({"detail": "No Product Specification Found"})
        
        return ProductImages.objects.filter(product=search_product.id)
   

class ProductAllListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Products.objects.all()
    
          
class ProductMostSellingListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    def get_queryset(self):
        return Products.objects.all().order_by('-sales')[:5]


class ProductDiscountedListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    def get_queryset(self):
        return Products.objects.all().order_by('-discount_percent')[:5]
    
class ProductShownListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Products.shown.all()

class FilterProductListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    def get_queryset(self):
        queryset = Products.objects.all()  # Start with all products

        category = self.request.query_params.get('categories', None)
        brand = self.request.query_params.get('brands', None)

        if category:
            categories = [category.strip() for category in category.split(',')]
            category_queryset = queryset.filter(category_id__in=categories)
        else:
            category_queryset = queryset.none() 

        if brand:
            brands = [brand.strip() for brand in brand.split(',')]
            brand_queryset = queryset.filter(brand_id__in=brands)
        else:
            brand_queryset = queryset.none() 
        
        
        final_queryset = category_queryset.union(brand_queryset)

        return final_queryset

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
    


class BrandDetailView(AllowAnyAPIView):
    def get(self, request, brand_id):
        try:
            data = Brands.objects.get(pk=brand_id)
            serializer = BrandSerializer(data, many=False)
        except:
            return Response({"detail" : "No Brand Found"}, status=404)
        return Response(serializer.data)
          
class BrandAllListView(GenericsAllowAnyAPIView):
    serializer_class = BrandSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name')
    def get_queryset(self):
        return Brands.objects.all()
    

class MostProductBrandListView(GenericsAllowAnyAPIView):
    serializer_class = BrandSerializer
    def get_queryset(self):
        return Brands.objects.annotate(
            total_product=Count('product_brands') 
        ).order_by('-total_product')[:6]


class MostProductCategoryListView(GenericsAllowAnyAPIView):
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Categories.objects.annotate(
            total_product=Count('product_categories') 
        ).order_by('-total_product')[:6]

class ProductSimilarListView(GenericsAllowAnyAPIView):
    serializer_class = ProductSerializer
    
    def get_queryset(self):
        product_slug = self.kwargs.get('product_slug')
        try:
            search_product = Products.objects.get(slug=product_slug)
        except Products.DoesNotExist:
            return NotFound({"detail": "No Product Found"})
        
        return (
            Products.objects
            .filter(
                Q(category=search_product.category) | Q(brand=search_product.brand)
            )
            .exclude(pk=search_product.pk)
            .order_by('-created_at')[:4]
        )