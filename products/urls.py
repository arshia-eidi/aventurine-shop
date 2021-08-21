from django.urls import path
from . import views


app_name = 'products'
urlpatterns = [
    path('', views.products_list, name='products_list'),
    path('category/<slug:slug>/', views.products_list, name='category_filter'),
    path('<int:pk>/<slug:slug>/', views.ProductDetail.as_view(), name='product_detail'),

]
