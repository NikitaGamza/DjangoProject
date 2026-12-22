from django.shortcuts import render
from catalog.models import Product

# Create your views here.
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