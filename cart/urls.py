from django.urls import path
from . import views

app_name = 'cart'
urlpatterns = [
    path('', views.detail, name='detail'),
    path('add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('remove_one/<int:product_id>/', views.cart_remove_one, name='cart_remove_one'),
    path('remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
]
