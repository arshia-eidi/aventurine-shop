from django.shortcuts import render, redirect
from django.db.models.functions import Greatest
from django.contrib.postgres.search import TrigramSimilarity
from .forms import SearchForm
from products.models import Product, Category


def home(request):
    context = {}
    return render(request, 'home.html', context)


def header(request, *args, **kwargs):
    products = Product.objects.all()
    form = SearchForm()
    if 'search' in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            data = form.cleaned_data['search']

    context = {'form': form}
    return render(request, 'shared/Header.html', context)


def search(request):
    # get data of search form
    data = request.GET.get('search')
    print(data)
    # search on prdocuts
    products = Product.objects.all().annotate(similarity=Greatest(
        TrigramSimilarity('title', data),
        TrigramSimilarity('description', data),
    )).filter(similarity__gt=0).order_by('-similarity')

    context = {'products': products}
    return render(request, 'shared/search.html', context)


def footer(request, *args, **kwargs):
    context = {}
    return render(request, 'shared/Footer.html', context)
