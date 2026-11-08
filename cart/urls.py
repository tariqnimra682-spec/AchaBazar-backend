from django.urls import path
from .views import CartView, AddToCartView, CartItemView

urlpatterns = [
    path('', CartView.as_view()),
    path('add/', AddToCartView.as_view()),
    path('items/<uuid:uid>/', CartItemView.as_view()),
]