from django.db import models
from django.contrib.auth.models import AbstractBaseUser
from .managers import MyUserManager


class User(AbstractBaseUser):
    email = models.CharField(max_length=200, verbose_name='ایمیل', unique=True, null=True, blank=True)
    phone = models.CharField(max_length=11, unique=True, verbose_name='شماره تلفن همراه')
    first_name = models.CharField(max_length=100, verbose_name='نام', null=True, blank=True)
    last_name = models.CharField(max_length=100, verbose_name='نام خانوادگی', null=True, blank=True)
    is_admin = models.BooleanField(default=False, verbose_name='ادمین')
    is_active = models.BooleanField(default=True, verbose_name='فعال')
    objects = MyUserManager()
    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = []

    def __str__(self):
        return str(self.phone)

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin

    def login(self):
        self.login()
        return User


class UserAddress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_address')
    first_name = models.CharField(max_length=100, verbose_name='نام گیرنده')
    last_name = models.CharField(max_length=100, verbose_name='نام خانوادگی گیرنده')
    state = models.CharField(max_length=50, verbose_name='استان')
    city = models.CharField(max_length=50, verbose_name='شهر')
    address = models.TextField(max_length=500, verbose_name='آدرس')
    postal_code = models.PositiveBigIntegerField(verbose_name='کد پستی')
    phone = models.CharField(max_length=11, verbose_name='شماره تماس')

    def __str__(self):
        return str(self.user)
