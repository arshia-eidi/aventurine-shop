from django.urls import path
from . import views

app_name = 'products'
urlpatterns = [
    path('', views.products_list, name='products_list'),
    path('category/<slug:slug>/', views.products_list, name='category_filter'),
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    path('user_comment_delete/<int:product_id>/<int:comment_id>/', views.user_comments_delete,
         name='user_comments_delete'),
    path('add_answer/<int:product_id>/<int:question_id>/', views.add_answer, name='add_answer'),
]
