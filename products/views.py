from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .forms import AddCommentForm, AddQuestionForm, AddAnswerForm
from .models import Product, ProductImages, Category, Comment, Question, Answer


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
    product = get_object_or_404(Product, id=id, slug=slug)
    product_images = ProductImages.objects.filter(product=product)
    comments = Comment.objects.filter(product=product, active=True)
    questions = Question.objects.filter(product=product, active=True)
    answers = Answer.objects.filter(question__product=product)
    answer_form = AddAnswerForm()

    if request.method == 'POST' and not request.user.is_authenticated:
        return redirect('accounts:login')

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

    if request.method == 'POST':
        question_form = AddQuestionForm(request.POST)
        if question_form.is_valid():
            new_question = question_form.save(commit=False)
            new_question.product = product
            new_question.user = request.user
            new_question.save()
            messages.success(request, 'پرسش شما ثبت شد!', 'success')
            return redirect('products:product_detail', product.id, product.slug)
    else:
        question_form = AddQuestionForm()

    context = {
        'product_images': product_images, 'product': product, 'comment_form': comment_form, 'comments': comments,
        'question_form': question_form, 'questions': questions, 'answer_form': answer_form, 'answers': answers,
    }

    return render(request, 'products/product_detail.html', context)


@login_required
def user_comments_delete(request, comment_id, product_id):
    if comment_id:
        product = get_object_or_404(Product, id=product_id)
        get_object_or_404(Comment, id=comment_id, user=request.user.id).delete()
        messages.success(request, 'نظر شما حذف شد!', 'danger')
        return redirect('products:product_detail', product.id, product.slug)
    else:
        return redirect('accounts:dashboard')


@login_required
def add_answer(request, product_id, question_id):
    product = get_object_or_404(Product, id=product_id)
    question = get_object_or_404(Question, pk=question_id)

    if request.method == 'POST':
        form = AddAnswerForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.user = request.user
            answer.question = question
            answer.save()
            messages.success(request, 'پاسخ شما ثبت شد!', 'success')
    return redirect('products:product_detail', product.id, product.slug)


@login_required
def user_question_delete(request, product_id, question_id):
    if question_id:
        product = get_object_or_404(Product, id=product_id)
        get_object_or_404(Question, id=question_id, user=request.user.id).delete()
        messages.success(request, 'پرسش شما حذف شد!', 'danger')
        return redirect('products:product_detail', product.id, product.slug)
    else:
        return redirect('accounts:dashboard')


@login_required
def user_answer_delete(request, product_id, answer_id):
    if answer_id:
        product = get_object_or_404(Product, id=product_id)
        get_object_or_404(Answer, pk=answer_id, user=request.user.id).delete()
        messages.success(request, 'پاسخ شما حذف شد!', 'danger')
        return redirect('products:product_detail', product.id, product.slug)
    else:
        return redirect('accounts:dashboard')
