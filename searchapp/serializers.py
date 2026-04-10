# from rest_framework import serializers
# from .models import Product

# class ProductSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Product
#         fields = '__all__'

from rest_framework import serializers
from .models import Product,Category

class ProductSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True)
    category = serializers.StringRelatedField() 

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'image','category']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']        