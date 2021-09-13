from django.contrib import admin
from .models import Product, Category, ProductImages, Comment, Question, Answer


class ProductImagesAdmin(admin.StackedInline):
    model = ProductImages


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'available')
    list_filter = ('available', 'created')
    raw_id_fields = ('categories',)
    inlines = (ProductImagesAdmin,)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_sub')
    list_filter = ('is_sub',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'body', 'active', 'product')
    list_editable = ('active',)
    list_filter = ('active', 'created')


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'active', 'user', 'product')
    list_editable = ('active',)
    list_filter = ('active', 'created')


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('answer', 'active', 'question', 'user')
    list_editable = ('active',)
    list_filter = ('active', 'created')
