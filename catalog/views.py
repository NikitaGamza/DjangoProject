from django.shortcuts import render
from catalog.models import Product
from django.views.generic import ListView

# Create your views here.

class ProductListView(ListView):
    model = Product

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Добавляем последнюю опубликованную статью
        context["latest_post"] = BlogPost.objects.filter(is_published=True).order_by("-created_at").first()
        return context

def home(request):
    products = Product.objects.all()
    context = {
        'products': products,
    }
    return render(request, 'home.html', context=context)

def contacts(request):
    return render(request, 'contacts.html')

def index(request, product_id):
    product = Product.objects.get(id=product_id)
    context = {
        'product': product,
    }
    return render(request, 'products/index.html', context=context)