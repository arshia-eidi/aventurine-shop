from random import randint

from django.utils.text import slugify
from kavenegar import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import views as auth_views, authenticate, login, logout
from django.urls import reverse_lazy
from django.core import validators

from products.models import Comment, Question, Answer
from .forms import UserLoginForm, UserRegistrationForm, PhoneLoginForm, VerifyCodeForm, EditUserForm, AddressForm
from .models import User, UserAddress


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email_or_phone = form.cleaned_data.get('email_or_phone')
            password = form.cleaned_data.get('password')

            if email_or_phone.isnumeric():
                if email_or_phone[0] == "0":
                    email_or_phone = email_or_phone.replace("0", "", 1)

            user = authenticate(request, phone=email_or_phone, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'شما با موفقیت وارد حساب خود شدید!', 'success')
                return redirect('home')
            else:
                messages.error(request, 'مشخصات وارد شده اشتباه است!', 'danger')
    else:
        form = UserLoginForm
    return render(request, 'accounts/login.html', {'form': form})


def user_register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(cd['phone'], cd['password'])
            user.save()
            messages.success(request, 'حساب کاربری شما ساخته شد!', 'success')
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def user_logout(request):
    logout(request)
    messages.success(request, 'شما از حساب خود خارج شدید!', 'success')
    return redirect('home')


def forgot_password(request):
    return render(request, 'accounts/forgot_password.html')


def phone_login(request):
    if request.method == 'POST':
        form = PhoneLoginForm(request.POST)
        if form.is_valid():
            global phone, rand_num
            phone = f"0{form.cleaned_data['phone']}"
            rand_num = randint(10000, 99999)
            api = KavenegarAPI(
                'HISTORICAL_VALUE_REMOVED')
            params = {'sender': '', 'receptor': phone, 'message': rand_num}
            api.sms_send(params)
            return redirect('accounts:verify')
    else:
        form = PhoneLoginForm()
    return render(request, 'accounts/get_phone.html', {'form': form})


# get verify code
def verify(request):
    if request.method == 'POST':
        form = VerifyCodeForm(request.POST)
        if form.is_valid():
            if rand_num == form.cleaned_data['code']:
                user = User.objects.get(phone=phone)
                login(request, user)
                messages.success(request, 'شما با موفقیت وارد حساب خود شدید!', 'success')
                return redirect('home')
            else:
                messages.error(request, 'کد اشتباه است!')
    else:
        form = VerifyCodeForm()
    context = {'form': form}
    return render(request, 'accounts/verify.html', context)


# this get email for sending password change link
class UserPassReset(auth_views.PasswordResetView):
    template_name = 'accounts/password_reset_form.html'
    success_url = reverse_lazy('accounts:password_reset_done')
    email_template_name = 'accounts/password_reset_email.html'


class PasswordResetDone(auth_views.PasswordResetDoneView):
    template_name = 'accounts/password_reset_done.html'


# user changing password form
class PasswordResetConfirm(auth_views.PasswordResetConfirmView):
    template_name = 'accounts/password_reset_confirm.html'
    success_url = reverse_lazy('accounts:login')

    def form_valid(self, form):
        user = form.save()
        messages.success(self.request, 'گذرواژه ی شما تغییر کرد! اکنون می توانید با گذرواژه ی جدید وارد شوید.',
                         'success')
        return super().form_valid(form)


class UserChangePassword(auth_views.PasswordChangeView):
    template_name = 'accounts/user_reset_password.html'
    success_url = reverse_lazy('accounts:user_dashboard')

    def form_valid(self, form):
        user = form.save()
        messages.success(self.request, 'گذرواژه ی شما تغییر کرد!', 'success')
        return super().form_valid(form)


@login_required
def user_dashboard(request):
    user = User.objects.get(id=request.user.id)
    context = {'user': user}
    return render(request, 'accounts/user_dashboard.html', context)


@login_required
def edit_user(request):
    user = get_object_or_404(User, id=request.user.id)
    if request.method == 'POST':
        form = EditUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'مشخصات تغییر یافت!', 'success')
            return redirect('accounts:user_dashboard')
    else:
        form = EditUserForm(instance=user)
    context = {'form': form}
    return render(request, 'accounts/edit_user.html', context)


@login_required
def user_address(request):
    addresses = UserAddress.objects.filter(user_id=request.user.id)
    context = {'addresses': addresses}
    return render(request, 'accounts/user_address.html', context)


@login_required
def user_address_edit(request, address_id):
    address = get_object_or_404(UserAddress, id=address_id, user=request.user.id)
    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            messages.success(request, 'نشانی تغییر یافت!', 'success')
            return redirect('accounts:user_address')
    else:
        form = AddressForm(instance=address)
    context = {'form': form}
    return render(request, 'accounts/user_address_edit.html', context)


@login_required
def user_address_delete(request, address_id):
    if address_id:
        get_object_or_404(UserAddress, id=address_id, user=request.user.id).delete()
        messages.success(request, 'نشانی حذف شد!', 'danger')
        return redirect('accounts:user_address')
    else:
        return redirect('accounts:dashboard')


@login_required
def user_address_add(request, user_id):
    if request.user.id == user_id:
        if request.method == 'POST':
            form = AddressForm(request.POST)
            if form.is_valid():
                new_address = form.save(commit=False)
                new_address.user = request.user
                new_address.save()
                messages.success(request, 'نشانی جدید اضافه شد!', 'success')
                return redirect('accounts:user_address')
        else:
            form = AddressForm()
        return render(request, 'accounts/user_address_add.html', {'form': form})
    else:
        return redirect('home')


@login_required
def user_comments(request):
    comments = Comment.objects.filter(user=request.user, active=True)
    return render(request, 'accounts/user_comments.html', {'comments': comments})


@login_required
def user_comments_delete(request, comment_id):
    if comment_id:
        get_object_or_404(Comment, id=comment_id, user=request.user.id, active=True).delete()
        messages.success(request, 'نظر شما حذف شد!', 'danger')
        return redirect('accounts:user_comments')
    else:
        return redirect('accounts:dashboard')


@login_required
def user_questions_and_answers(request):
    questions = Question.objects.filter(user=request.user, active=True)
    answers = Answer.objects.filter(user=request.user, active=True)
    return render(request, 'accounts/user_Q&A.html', {'answers': answers, 'questions': questions})


@login_required
def user_questions_delete(request, question_id):
    if question_id:
        get_object_or_404(Question, id=question_id, user=request.user.id, active=True).delete()
        messages.success(request, 'پرسش شما حذف شد!', 'danger')
        return redirect('accounts:user_questions_and_answers')
    else:
        return redirect('accounts:dashboard')


@login_required
def user_answers_delete(request, answer_id):
    if answer_id:
        get_object_or_404(Answer, id=answer_id, user=request.user.id, active=True).delete()
        messages.success(request, 'پاسخ شما حذف شد!', 'danger')
        return redirect('accounts:user_questions_and_answers')
    else:
        return redirect('accounts:dashboard')
