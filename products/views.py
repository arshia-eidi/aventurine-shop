from django.shortcuts import render
from django.views.generic import ListView

from .models import Product


class Products(ListView):
    template_name = 'products/products_list.html'
    queryset = Product.objects.all()
    context_object_name = 'products'
    ordering = ['-created']
    paginate_by = 36


    # def get_queryset(self):
    #     order_by = self.request.GET.get('order_by') or '-created'
    #     qs = super().get_queryset()
    #     return qs.order_by(order_by)

# def products_list(request, ordering):
#     products = Product.objects.all()
#     ordering = [ordering]
#     context = {'products': products}
#     return render(request, 'products/products_list.html', context)
