from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.forms import AddressForm, EditUserForm
from accounts.models import UserAddress
from cart.cart import Cart

from .models import Order, OrderItem


@login_required
def order_confirm(request):
    add_address_form = AddressForm()
    user_form = EditUserForm(instance=request.user)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'address':
            add_address_form = AddressForm(request.POST)
            if add_address_form.is_valid():
                address = add_address_form.save(commit=False)
                address.user = request.user
                address.save()
                return redirect('orders:order_confirm')
        elif action == 'profile':
            user_form = EditUserForm(request.POST, instance=request.user)
            if user_form.is_valid():
                user_form.save()
                return redirect('orders:order_confirm')
    return render(request, 'orders/order_confirm.html', {
        'addresses': request.user.user_address.all(),
        'add_address_form': add_address_form,
        'user_form': user_form,
        'cart': Cart(request),
    })


@login_required
def orders_list(request):
    return render(request, 'orders/orders_list.html', {'orders': request.user.orders.all()})


@login_required
@require_POST
def order_create(request):
    address_id = request.POST.get('shipping', '')
    if not address_id.isascii() or not address_id.isdecimal() or len(address_id) > 19:
        messages.error(request, 'لطفا یک آدرس انتخاب کنید.')
        return redirect('orders:order_confirm')
    address = get_object_or_404(UserAddress, user=request.user, pk=address_id)
    cart = Cart(request)
    items = list(cart)
    if not items or len(items) != len(cart.cart) or any(
        not item['product'].available or item['quantity'] > item['product'].quantity
        for item in items
    ):
        messages.error(request, 'سبد خرید خالی است یا موجودی کالا تغییر کرده است.')
        return redirect('cart:detail')
    with transaction.atomic():
        order = Order.objects.create(user=request.user, address=address)
        OrderItem.objects.bulk_create([
            OrderItem(order=order, product=item['product'], price=item['price'], quantity=item['quantity'])
            for item in items
        ])
    cart.clear()
    return redirect('orders:order_detail', order.pk)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, user=request.user, pk=order_id)
    return render(request, 'orders/order_detail.html', {
        'order': order,
        'order_items': order.items.all(),
    })
