from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from products.models import Product
from .models import Cart, CartItem
from .serializers import CartSerializer


def get_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


def cart_response(cart, request, status=200):
    return Response(CartSerializer(cart, context={'request': request}).data, status=status)


class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return cart_response(get_cart(request.user), request)


class AddToCartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        product = get_object_or_404(Product, uid=request.data.get('product'))
        quantity = int(request.data.get('quantity', 1))
        if quantity < 1:
            return Response({'detail': 'Quantity 1 ya zyada honi chahiye.'}, status=400)
        cart = get_cart(request.user)
        item, created = CartItem.objects.get_or_create(
            cart=cart, product=product, defaults={'quantity': quantity}
        )
        if not created:
            item.quantity += quantity
            item.save()
        return cart_response(cart, request, 201)


class CartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, uid):
        item = get_object_or_404(CartItem, uid=uid, cart__user=request.user)
        quantity = int(request.data.get('quantity', item.quantity))
        if quantity < 1:
            return Response({'detail': 'Quantity 1 ya zyada honi chahiye.'}, status=400)
        item.quantity = quantity
        item.save()
        return cart_response(item.cart, request)

    def delete(self, request, uid):
        item = get_object_or_404(CartItem, uid=uid, cart__user=request.user)
        cart = item.cart
        item.delete()
        return cart_response(cart, request)
