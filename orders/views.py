from django.db import transaction
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from cart.views import get_cart
from .models import Order, OrderItem
from .serializers import OrderSerializer, CheckoutSerializer


class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cart = get_cart(request.user)
        items = list(cart.items.select_related('product'))
        if not items:
            return Response({'detail': 'Cart khali hai.'}, status=400)

        with transaction.atomic():
            order = Order.objects.create(
                user=request.user,
                total=sum(i.product.price * i.quantity for i in items),
                **serializer.validated_data,
            )
            OrderItem.objects.bulk_create([
                OrderItem(
                    order=order,
                    product=i.product,
                    product_name=i.product.product_name,
                    price=i.product.price,
                    quantity=i.quantity,
                )
                for i in items
            ])
            cart.items.all().delete()

        return Response(OrderSerializer(order).data, status=201)


class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')


class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'uid'

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')
