from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator

from .forms import AddReplyForm, AddCommentForm
from .models import Product, ProductImages, Category, Comment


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


def product_detail(request, id, slug):
    product = Product.objects.get(id=id)
    product_images = ProductImages.objects.filter(product=product)
    comments = Comment.objects.filter(product=product, is_reply=False, active=True)
    reply_form = AddReplyForm()

    if request.method == 'POST':
        comment_form = AddCommentForm(request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.product = product
            new_comment.user = request.user
            new_comment.save()
            messages.success(request, 'کامنت شما ثبت شد!', 'success')
            return redirect('products:product_detail', product.id, product.slug)
    else:
        comment_form = AddCommentForm()

    context = {
        'product_images': product_images, 'product': product, 'comment_form': comment_form, 'comments': comments,
        'reply': reply_form
    }
    return render(request, 'products/product_detail.html', context)


@login_required
def add_reply(request, product_id, comment_id):
    product = get_object_or_404(Product, id=product_id)
    comment = get_object_or_404(Comment, pk=comment_id)
    if request.method == 'POST':
        form = AddReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.user = request.user
            reply.product = product
            reply.reply = comment
            reply.is_reply = True
            reply.save()
            messages.success(request, 'کامنت شما ثبت شد!', 'success')
    return redirect('products:product_detail', product.id, product.slug)


@login_required
def user_comments_delete(request, comment_id, product_id):
    if comment_id:
        product = get_object_or_404(Product, id=product_id)
        get_object_or_404(Comment, id=comment_id, user=request.user.id).delete()
        messages.success(request, 'نظر شما حذف شد!', 'danger')
        return redirect('products:product_detail', product.id, product.slug)
    else:
        return redirect('accounts:dashboard')
