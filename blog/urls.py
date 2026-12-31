# blog/urls.py

from django.urls import path

from .views import BlogPostListView, BlogPostCreateView

app_name = "blog"


urlpatterns = [
    path("", BlogPostListView.as_view(), name="list"),
    path("create/", BlogPostCreateView.as_view(), name="create"),
]