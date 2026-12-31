# blog/urls.py

from django.urls import path

from .views import BlogPostListView, BlogPostCreateView, BlogPostDetailView

app_name = "blog"


urlpatterns = [
    path("", BlogPostListView.as_view(), name="list"),
    path("<int:pk>/", BlogPostDetailView.as_view(), name="detail"),
    path("create/", BlogPostCreateView.as_view(), name="create"),
]