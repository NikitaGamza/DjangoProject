from django.shortcuts import render
from catalog.models import Product
from django.views.generic import ListView

# Create your views here.
class ProductListView(ListView):
    template_name = 'home.html'
    context_object_name = 'products'
    def get_queryset(self):
        return Product.objects.all()


# def home(request):
#     products = Product.objects.all()
#     context = {
#         'products': products,
#     }
#     return render(request, 'home.html', context=context)

def contacts(request):
    return render(request, 'contacts.html')

def index(request, product_id):
    product = Product.objects.get(id=product_id)
    context = {
        'product': product,
    }
    return render(request, 'products/index.html', context=context)