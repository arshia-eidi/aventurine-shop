from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator
from .models import Product, ProductImages, Category


def products_list(request, slug=None):
    products = Product.objects.all().order_by('-created')
    categories = Category.objects.filter(is_sub=False)

    if slug:
        category = get_object_or_404(Category, slug=slug)
        products = products.filter(categories=category)

    paginator = Paginator(products, 36)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {'products': products, 'categories': categories, 'page_obj': page_obj}
    return render(request, 'products/products_list.html', context)


class ProductDetail(DetailView):
    template_name = 'products/product_detail.html'
    model = Product

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(**kwargs)
        product = Product.objects.get(pk=self.kwargs['pk'])
        context['product_images'] = ProductImages.objects.filter(product=product)
        return context
