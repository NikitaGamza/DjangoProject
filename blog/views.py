from django.shortcuts import render
from blog.models import BlogPost
from django.views.generic import ListView

# Create your views here.
# Read - весь список.
class BlogPostListView(ListView):
    model = BlogPost

    def get_queryset(self):
        # Показываем только опубликованные статьи.
        return BlogPost.objects.filter(is_published=True).order_by("-created_at")