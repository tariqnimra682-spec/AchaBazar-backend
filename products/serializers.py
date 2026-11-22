from rest_framework import serializers
from .models import Category, Product, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['uid', 'category_name', 'category_image']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['uid', 'image']


class ProductSerializer(serializers.ModelSerializer):
    product_images = ProductImageSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.category_name', read_only=True)
    avg_rating = serializers.SerializerMethodField()
    review_count = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['uid', 'product_name', 'price', 'category', 'category_name',
                  'product_images', 'avg_rating', 'review_count']

    def get_avg_rating(self, obj):
        value = getattr(obj, 'avg_rating', None)
        return round(value, 1) if value is not None else None

    def get_review_count(self, obj):
        return getattr(obj, 'review_count', 0)