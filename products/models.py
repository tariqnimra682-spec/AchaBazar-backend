from django.db import models
import uuid
from django.db import models


class BaseModels(models.Model):
    uid = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(BaseModels):
    category_name = models.CharField(max_length=100)
    category_image = models.ImageField(upload_to='categories')

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.category_name


class Product(BaseModels):
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    price = models.IntegerField()

    def __str__(self):
        return self.product_name


class ProductImage(BaseModels):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_images')
    image = models.ImageField(upload_to='product')
