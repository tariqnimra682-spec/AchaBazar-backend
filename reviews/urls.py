from django.urls import path
from .views import ReviewListCreateView, ReviewDetailView

urlpatterns = [
    path('products/<uuid:product_uid>/reviews/', ReviewListCreateView.as_view()),
    path('reviews/<uuid:uid>/', ReviewDetailView.as_view()),
]