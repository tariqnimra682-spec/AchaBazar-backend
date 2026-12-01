"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from .admin_views import DashboardView, AdminOrderListView, AdminOrderStatusView
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/cart/', include('cart.urls')),
    path('api/orders/', include('orders.urls')),
    path('api/', include('products.urls')),
    path('api/', include('reviews.urls')),
    path('api/auth/', include('accounts.urls')),
    path('api/admin/dashboard/', DashboardView.as_view()),
    path('api/admin/orders/', AdminOrderListView.as_view()),
    path('api/admin/orders/<uuid:uid>/status/', AdminOrderStatusView.as_view()),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)