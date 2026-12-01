from django.contrib import admin
from .models import Category, Product, ProductImage

admin.site.site_header = 'AchaBazar Admin'
admin.site.site_title = 'AchaBazar'
admin.site.index_title = 'Store Management'


class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['category_name', 'created_at']
    search_fields = ['category_name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'category', 'price', 'created_at']
    list_filter = ['category']
    search_fields = ['product_name']
    inlines = [ProductImageInline]
