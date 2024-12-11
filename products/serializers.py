from rest_framework import serializers
from .models import Products, Categories

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Categories
        fields = '__all__'
        
class ProductSerializer(serializers.ModelSerializer):
    category_detail = Categories(source='category', required=False, read_only=True)
    class Meta:
        model = Products
        fields = '__all__'