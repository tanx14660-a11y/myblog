from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.article_list, name="article_list"),
    path("register/", views.register, name="register"),
    path("article/new/", views.article_create, name="article_create"),
    path("article/<int:pk>/", views.article_detail, name="article_detail"),
    path("article/<int:pk>/edit/", views.article_edit, name="article_edit"),
    path("article/<int:pk>/delete/", views.article_delete, name="article_delete"),
    path("my-articles/", views.my_articles, name="my_articles"),
]