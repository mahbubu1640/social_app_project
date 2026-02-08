# from django.urls import path
# from . import views

# urlpatterns = [

#     path('', views.home, name='social_home'),
#     path('create/', views.create_post, name='create'),
#     path('search/', views.search_posts, name='search'),
#     path('like/<int:id>/', views.like_post, name='like'),
#     path('comment/<int:id>/', views.add_comment, name='comment'),
#     path('recommend/', views.recommend, name='recommend'),
# ]

from django.urls import path
from . import views

app_name = "social_app"   # ⭐ VERY IMPORTANT (namespace)

urlpatterns = [

    path('', views.home, name='home'),

    path('create/', views.create_post, name='create'),

    path('search/', views.search_posts, name='search'),

    path('like/<int:id>/', views.like_post, name='like'),

    path('comment/<int:id>/', views.add_comment, name='comment'),

    path('recommend/', views.recommend, name='recommend'),
]
