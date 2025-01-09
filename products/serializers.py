from rest_framework import serializers
from .models import Products, Categories, ProductSpecifications, ProductImages

class CategorySerializer(serializers.ModelSerializer):

    total_product = serializers.SerializerMethodField()
    class Meta:
        model = Categories
        fields = '__all__'

    def get_total_product(self, obj):
        return obj.product_categories.count()

class ProductSpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSpecifications
        fields = '__all__'

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImages
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_slug = serializers.CharField(source='category.slug', read_only=True)
    class Meta:
        model = Products
        fields = '__all__'


class ProductSearchSerializer(serializers.ModelSerializer):
    type = serializers.SerializerMethodField()

    class Meta:
        model = Products
        fields = ['id', 'name', 'slug', 'description', 'main_img', 'type']

    def get_type(self, obj):
        return "Product" 