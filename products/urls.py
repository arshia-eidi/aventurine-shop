from django.urls import path
from . import views

app_name = 'products'
urlpatterns = [
    path('', views.products_list, name='products_list'),
    path('category/<slug:slug>/', views.products_list, name='category_filter'),
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    path('add_reply/<int:product_id>/<int:comment_id>/', views.add_reply, name='add_reply'),
    path('user_comment_delete/<int:product_id>/<int:comment_id>/', views.user_comments_delete,
         name='user_comments_delete'),
]
