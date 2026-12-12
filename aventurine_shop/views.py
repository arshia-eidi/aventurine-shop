from django.shortcuts import render, redirect
from django.db.models import Q
from .forms import SearchForm
from cart.cart import Cart
from products.models import Product, Category


def home(request):
    context = {}
    return render(request, 'home.html', context)


def header(request, *args, **kwargs):
    products = Product.objects.all()
    cart = Cart(request)
    form = SearchForm()
    if 'search' in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            data = form.cleaned_data['search']

    context = {'form': form, 'cart': cart}
    return render(request, 'shared/Header.html', context)


def search(request):
    query = request.GET.get('search', '').strip()
    products = Product.objects.filter(
        Q(title__icontains=query) | Q(description__icontains=query)
    ) if query else Product.objects.none()

    context = {'products': products}
    return render(request, 'shared/search.html', context)


def footer(request, *args, **kwargs):
    cart = Cart(request)
    context = {'cart': cart}
    return render(request, 'shared/Footer.html', context)
