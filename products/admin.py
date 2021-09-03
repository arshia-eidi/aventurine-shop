from django.contrib import admin
from .models import Product, Category, ProductImages, Comment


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
    list_display = ('user', 'product', '__body__', 'active')
    list_editable = ('active',)
    list_filter = ('active', 'created')
