from django.shortcuts import render
from catalog.models import Product
from django.views.generic import ListView, DetailView, TemplateView


# Create your views here.
class ProductListView(ListView):
    template_name = 'home.html'
    context_object_name = 'products'
    def get_queryset(self):
        return Product.objects.all()

class ProductDetailView(DetailView):
    model = Product
    pk_url_kwarg = "product_id"
    template_name = 'products/index.html'
    context_object_name = 'product'

class ContactUsView(TemplateView):
    template_name = 'contacts.html'
