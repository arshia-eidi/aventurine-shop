from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .forms import UserCreationForm, UserChangeForm
from .models import User, UserAddress
from django.contrib.auth.models import Group


class UserAdmin(BaseUserAdmin):
    # form in admin that you can change user informations
    form = UserChangeForm
    # form in admin that you can create user
    add_form = UserCreationForm
    list_display = ('phone', 'first_name', 'last_name', 'is_admin', 'is_active')
    list_filter = ('is_admin', 'is_active')
    fieldsets = (
        (None, {'fields': ('phone', 'password')}),
        ('مشخصات شخصی', {'fields': ('first_name', 'last_name', 'email', 'is_active',)}),
        ('دسترسی ها', {'fields': ('is_admin',)}),
    )
    add_fieldsets = (
        (None, {'fields': ('phone', 'password1', 'password2')}),
    )
    search_fields = ('email', 'phone', 'first_name', 'last_name')
    ordering = ('phone',)
    filter_horizontal = ()


class UserAddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'first_name', 'last_name', 'city', 'postal_code', 'phone')
    search_fields = ('user', 'first_name', 'last_name', 'state', 'city', 'postal_code', 'phone')


admin.site.register(User, UserAdmin)
admin.site.register(UserAddress, UserAddressAdmin)
admin.site.unregister(Group)
