from django.urls import path
from . import views

app_name = 'accounts'
urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('phone_login/', views.phone_login, name='phone_login'),
    path('verify/', views.verify, name='verify'),
    path('reset/', views.UserPassReset.as_view(), name='reset'),
    path('reset/done/', views.PasswordResetDone.as_view(), name='password_reset_done'),
    path('confirm/<uidb64>/<token>/', views.PasswordResetConfirm.as_view(), name='password_reset_confirm'),
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('dashboard/reset_password', views.UserChangePassword.as_view(), name='user_reset_password'),
    path('dashboard/edit_user/', views.edit_user, name='edit_user'),
    path('dashboard/user_address', views.user_address, name='user_address'),
    path('dashboard/user_address_edit/<int:address_id>', views.user_address_edit, name='user_address_edit'),
    path('dashboard/user_address_delete/<int:address_id>', views.user_address_delete, name='user_address_delete'),
    path('dashboard/user_address_add/<int:user_id>', views.user_address_add, name='user_address_add'),
    path('dashboard/user_comments', views.user_comments, name='user_comments'),
    path('dashboard/user_comment_delete/<int:comment_id>', views.user_comments_delete, name='user_comments_delete'),
    path('dashboard/user_questions_and_answers', views.user_questions_and_answers,
         name='user_questions_and_answers'),
    path('dashboard/user_question_delete/<int:question_id>', views.user_questions_delete, name='user_question_delete'),
    path('dashboard/user_answer_delete/<int:answer_id>', views.user_answers_delete, name='user_answers_delete')

]
