from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings
# from .views import ProductListView

app_name = 'catalog'

urlpatterns = [
    # path('', views.home, name='home'),
    path('', views.ProductListView.as_view(), name='home'),
    path('contacts', views.contacts, name='contact'),
    path('products/index/<int:product_id>', views.index, name='index'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)