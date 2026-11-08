from django.urls import path
from .views import CheckoutView, OrderListView, OrderDetailView

urlpatterns = [
    path('', OrderListView.as_view()),
    path('checkout/', CheckoutView.as_view()),
    path('<uuid:uid>/', OrderDetailView.as_view()),
]