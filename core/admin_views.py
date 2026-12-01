from django.contrib.auth.models import User
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404
from rest_framework import filters, generics
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

from orders.models import Order
from orders.serializers import OrderSerializer
from products.models import Category, Product


class DashboardView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        orders = Order.objects.all()
        revenue = orders.exclude(status='cancelled').aggregate(t=Sum('total'))['t'] or 0
        by_status = {r['status']: r['n'] for r in orders.values('status').annotate(n=Count('pk'))}
        recent = OrderSerializer(orders.prefetch_related('items')[:5], many=True).data
        return Response({
            'total_orders': orders.count(),
            'total_revenue': revenue,
            'total_customers': User.objects.filter(is_staff=False).count(),
            'total_products': Product.objects.count(),
            'total_categories': Category.objects.count(),
            'orders_by_status': by_status,
            'recent_orders': recent,
        })


class AdminOrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]
    filter_backends = [filters.SearchFilter]
    search_fields = ['full_name', 'phone', 'user__username']

    def get_queryset(self):
        qs = Order.objects.prefetch_related('items')
        status = self.request.query_params.get('status')
        return qs.filter(status=status) if status else qs


class AdminOrderStatusView(APIView):
    permission_classes = [IsAdminUser]

    def patch(self, request, uid):
        order = get_object_or_404(Order, uid=uid)
        status = request.data.get('status')
        if status not in dict(Order.STATUS_CHOICES):
            return Response({'detail': 'Galat status.'}, status=400)
        order.status = status
        order.save()
        return Response(OrderSerializer(order).data)