from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from cart.models import CartItem
from .models import Order

@login_required
def checkout(request):

    cart_items = CartItem.objects.all()

    for item in cart_items:
        Order.objects.create(
            user=request.user,
            product=item.product,
            quantity=item.quantity,
            total_price=item.product.price * item.quantity
        )

    cart_items.delete()

    return redirect('order_history')

@login_required
def order_history(request):

    orders = Order.objects.filter(user=request.user)

    return render(request, 'orders/history.html', {'orders': orders})
