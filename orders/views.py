from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.utils.html import format_html
from cart.cart import Cart
from accounts.forms import AddressForm, EditUserForm
from accounts.models import UserAddress, User
from .forms import ChoiceAddress
from .models import Order, OrderItem
from cart.cart import Cart


@login_required
def order_confirm(request):
    cart = Cart(request)
    user = get_object_or_404(User, id=request.user.id)
    first_name = request.user.first_name
    last_name = request.user.last_name
    addresses = request.user.user_address.all()
    choice_address = ChoiceAddress()
    address_values = []
    for address in addresses:
        address_values.append(tuple((address.id, format_html(
            f"""<tr><td><div class="custom-control custom-radio"><input class="custom-control-input" id="{address.id}" name="shipping" value="{address.id}" type="radio"><label class="custom-control-label text-body text-nowrap" for="{address.id}">{address.state}, {address.city}</label></div></td><td>{address.address}</td><td>شماره تماس: {address.phone}</td><td>کد پستی: {address.postal_code}</td><td>{address.first_name} {address.last_name}</td></tr>"""
        ))))
    choice_address.fields['addresses'].choices = address_values


    if request.method == 'POST':
        add_address_form = AddressForm(request.POST)
        if add_address_form.is_valid():
            new_address = add_address_form.save(commit=False)
            new_address.user = request.user
            new_address.save()
            messages.success(request, 'نشانی جدید اضافه شد!', 'success')
            return redirect('orders:order_confirm')
    else:
        add_address_form = AddressForm()


    if request.method == 'POST':
        user_form = EditUserForm(request.POST, instance=user)
        if user_form.is_valid():
            user_form.save()
            messages.success(request, 'مشخصات تغییر یافت!', 'success')
            return redirect('orders:order_confirm')
    else:
        user_form = EditUserForm(instance=user)

    if request.GET:
        address_id = request.GET['shipping']
        global order_address
        order_address = get_object_or_404(UserAddress, user=request.user.id, id=address_id)
    else:
        order_address = None

    context = {
        'choice_address': choice_address,
        'add_address_form': add_address_form,
        'order_address': order_address,
        'cart': cart,
        'address_values': address_values,
        'first_name': first_name,
        'last_name': last_name,
        'user_form': user_form,
    }
    return render(request, 'orders/order_confirm.html', context)


@login_required
def orders_list(request):
    orders = request.user.orders.all()
    context = {'orders': orders}
    return render(request, 'orders/orders_list.html', context)


@login_required
def order_create(request):
    cart = Cart(request)
    order = Order.objects.create(user=request.user, address=order_address)
    for item in cart:
        OrderItem.objects.create(order=order, product=item['product'], price=item['price'],
                                 quantity=item['quantity'])
    cart.clear()
    return redirect('orders:order_detail', order.id)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, user=request.user, id=order_id)
    order_items = OrderItem.objects.filter(order=order)
    context = {'order': order, 'order_items': order_items}
    return render(request, 'orders/order_detail.html', context)
