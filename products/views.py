from rest_framework import viewsets, filters
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from django.db.models import Avg, Count


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = None


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
     queryset = (
        Product.objects.select_related('category')
        .prefetch_related('product_images')
        .annotate(avg_rating=Avg('reviews__rating'), review_count=Count('reviews'))
    )
     serializer_class = ProductSerializer
     filter_backends = [filters.SearchFilter, filters.OrderingFilter]
     search_fields = ['product_name', 'category__category_name']
     ordering_fields = ['price', 'created_at', 'avg_rating']
     ordering = ['-created_at']
     
     def get_queryset(self):
        qs = super().get_queryset()
        p = self.request.query_params
        if p.get('category'):
            qs = qs.filter(category=p['category'])
        if p.get('min_price'):
            qs = qs.filter(price__gte=p['min_price'])
        if p.get('max_price'):
            qs = qs.filter(price__lte=p['max_price'])
        return qs