from django.db import models
from django.urls import reverse
import os
import datetime
from ckeditor_uploader.fields import RichTextUploadingField

from accounts.models import User

current_time = datetime.datetime.now()


class Category(models.Model):
    main_category = models.ForeignKey('self', on_delete=models.CASCADE, related_name='scategory', null=True, blank=True,
                                      verbose_name='دسته بندی بزرگ')
    is_sub = models.BooleanField(default=False, verbose_name='دسته بندی کوچک')
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'دسته بندی'
        verbose_name_plural = 'دسته بندی ها'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('products:category_filter', args=[self.slug, ])


class Product(models.Model):
    categories = models.ManyToManyField(Category, related_name='products', verbose_name='دسته بندی ها')
    title = models.CharField(max_length=200, verbose_name='عنوان محصول')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='عنوان در URL')
    color = models.CharField(max_length=50, verbose_name='رنگ', null=True, blank=True)
    kind = models.CharField(max_length=100, verbose_name='جنس', null=True, blank=True)
    weight = models.CharField(max_length=50, verbose_name='وزن', null=True, blank=True)
    size = models.CharField(max_length=50, verbose_name='سایز', null=True, blank=True)
    dimensions = models.CharField(max_length=100, verbose_name='ابعاد', null=True, blank=True)
    main_image = models.ImageField(upload_to=f"products/{current_time.year}/{current_time.month}/",
                                   verbose_name='عکس اصلی')
    description = RichTextUploadingField(verbose_name='توضیحات', null=True, blank=True)
    price = models.PositiveBigIntegerField(verbose_name='قیمت')
    quantity = models.IntegerField(verbose_name='تعداد')
    available = models.BooleanField(default=True, verbose_name='موجودی')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created',)
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'

    def __str__(self):
        return self.title


class ProductImages(models.Model):
    product = models.ForeignKey(Product, default=None, on_delete=models.CASCADE, verbose_name='محصول',
                                related_name='iproduct')
    images = models.FileField(upload_to=f"products/{current_time.year}/{current_time.month}/", verbose_name='عکس ها')

    class Meta:
        verbose_name = 'عکس های محصولات'
        verbose_name_plural = 'عکس های محصولات'

    def __str__(self):
        return 'عکس'


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ucomment', verbose_name='کاربر')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='pcomment', verbose_name='محصول')
    body = models.TextField(max_length=400, verbose_name='متن')
    created = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=False, verbose_name='تایید')

    def __str__(self):
        return f'{self.user} - {self.body[:30]}'

    class Meta:
        ordering = ('-created',)
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'


class Question(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uquestion', verbose_name='کاربر')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='pquestion', verbose_name='محصول')
    active = models.BooleanField(default=False, verbose_name='تایید')
    question = models.CharField(max_length=100, verbose_name='پرسش')
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.question}'

    class Meta:
        ordering = ('-created',)
        verbose_name = 'پرسش'
        verbose_name_plural = 'پرسش ها'


class Answer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uanswer', verbose_name='کاربر')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='qanswer', verbose_name='پرسش')
    answer = models.CharField(max_length=100, verbose_name='پاسخ')
    active = models.BooleanField(default=False, verbose_name='تایید')
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.answer}'

    class Meta:
        ordering = ('-created',)
        verbose_name = 'پاسخ'
        verbose_name_plural = 'پاسخ ها'
