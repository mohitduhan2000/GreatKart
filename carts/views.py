
from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404

from store.models import Product
from .models import Cart, CartItem


def _cart_id(request):
    """Get the current session ID."""
    if not request.session.session_key:
        request.session.create()

    return request.session.session_key


def add_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_id = _cart_id(request)

    cart, created = Cart.objects.get_or_create(
        cart_id=cart_id
    )

    cart_item, created = CartItem.objects.get_or_create(
        product=product,
        cart=cart,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.is_active = True
        cart_item.save()

    return redirect('cart')


def cart(request):
    cart_items = []
    total = Decimal('0.00')
    tax = Decimal('0.00')
    grand_total = Decimal('0.00')

    if request.session.session_key:
        try:
            cart_obj = Cart.objects.get(
                cart_id=request.session.session_key
            )

            cart_items = CartItem.objects.filter(
                cart=cart_obj,
                is_active=True
            ).select_related('product')

            for item in cart_items:
                total += item.sub_total()

            tax = total * Decimal('0.02')
            grand_total = total + tax

        except Cart.DoesNotExist:
            pass

    context = {
        'cart_items': cart_items,
        'total': total,
        'tax': tax,
        'grand_total': grand_total,
    }

    return render(request, 'cart.html', context)


def remove_cart(request, product_id):
    cart_id = _cart_id(request)

    cart_obj = get_object_or_404(
        Cart,
        cart_id=cart_id
    )

    cart_item = get_object_or_404(
        CartItem,
        cart=cart_obj,
        product_id=product_id
    )

    cart_item.delete()

    return redirect('cart')


def clear_cart(request):
    if request.session.session_key:
        try:
            cart_obj = Cart.objects.get(
                cart_id=request.session.session_key
            )

            cart_obj.items.all().delete()

        except Cart.DoesNotExist:
            pass

    return redirect('cart')


def update_cart(request, product_id, action):
    cart_id = _cart_id(request)

    cart_obj = get_object_or_404(
        Cart,
        cart_id=cart_id
    )

    cart_item = get_object_or_404(
        CartItem,
        cart=cart_obj,
        product_id=product_id
    )

    if action == 'increase':
        cart_item.quantity += 1
        cart_item.save()

    elif action == 'decrease':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()

    return redirect('cart')
