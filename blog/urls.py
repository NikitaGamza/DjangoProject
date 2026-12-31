# blog/urls.py

from django.urls import path

from .views import BlogPostListView

app_name = "blog"


urlpatterns = [
    path("", BlogPostListView.as_view(), name="list"),
]