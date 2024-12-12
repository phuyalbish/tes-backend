from rest_framework import serializers
from .models import Products, Categories, ProductSpecifications

class CategorySerializer(serializers.ModelSerializer):

    total_product = serializers.SerializerMethodField()
    class Meta:
        model = Categories
        fields = '__all__'

    def get_total_product(self, obj):
        return obj.product_categories.count()

class ProductSpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSpecifications
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    product_specs = ProductSpecsSerializer(read_only=True)
    class Meta:
        model = Products
        fields = '__all__'
