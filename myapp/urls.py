from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('students/', views.student_list, name='student_list'),

    path('students/create/', views.student_create, name='student_create'),

    path('students/update/<int:id>/', views.student_update, name='student_update'),

    path('students/delete/<int:id>/', views.student_delete, name='student_delete'),

    path('register/', views.register, name='register'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

]
