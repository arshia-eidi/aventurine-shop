from django import forms
from django.contrib.auth import authenticate
from django.core import validators
from .models import User, UserAddress
from django.contrib.auth.forms import ReadOnlyPasswordHashField, AuthenticationForm


class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='confirm password', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('phone',)

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password1'] and cd['password2'] and cd['password1'] != cd['password2']:
            raise forms.ValidationError('passwords must be match')
        return cd['password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField()

    class Meta:
        model = User
        fields = ('phone', 'password',)

    def clean_password(self):
        return self.initial['password']


class UserLoginForm(forms.Form):
    email_or_phone = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label='شماره تلفن همراه و یا ایمیل',
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label='گذرواژه',
    )

    def clean_email_or_phone(self):
        email_or_phone = self.cleaned_data.get('email_or_phone')
        if email_or_phone[0] == "0":
            clean_phone = email_or_phone.replace("0", "")
        return email_or_phone


class UserRegistrationForm(forms.Form):
    phone = forms.IntegerField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label='تلفن همراه',
    )
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label='نام',
    )
    last_name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label='نام خانوادگی',
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label='گذرواژه',
    )
    re_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label='تایید گذرواژه',
    )

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        is_exists_user_by_phone = User.objects.filter(phone=phone).exists()
        if is_exists_user_by_phone:
            raise forms.ValidationError('این شماره قبلا ثبت نام کرده است!')

        if len(str(phone)) < 10:
            raise forms.ValidationError('شماره نامعتبر است!')
        if len(str(phone)) > 11:
            raise forms.ValidationError('شماره نامعتبر است!')

        return phone

    def clean_re_password(self):
        password = self.cleaned_data.get('password')
        re_password = self.cleaned_data.get('re_password')

        if password != re_password:
            raise forms.ValidationError('کلمه های عبور مطابقت ندارند!')

        if len(str(password)) < 8:
            raise forms.ValidationError('گذرواژه کوتاه است!')
        return re_password


class PhoneLoginForm(forms.Form):
    phone = forms.IntegerField()

    def clean_phone(self):
        phone = User.objects.filter(phone=self.cleaned_data['phone'])
        return self.cleaned_data['phone']


class VerifyCodeForm(forms.Form):
    code = forms.IntegerField(max_value=5)


class EditUserForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name')
        widgets = {
            'email': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
        }



class AddressForm(forms.ModelForm):
    class Meta:
        model = UserAddress
        fields = ('first_name', 'last_name', 'state', 'city', 'address', 'postal_code', 'phone')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
        }

