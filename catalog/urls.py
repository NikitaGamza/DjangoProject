from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

app_name = 'catalog'

urlpatterns = [
    # path('', views.home, name='home'),
    path('', views.ProductListView.as_view(), name='home'),
    path('products/index/<int:product_id>', views.ProductDetailView.as_view(), name='index'),

    path('contacts', views.ContactUsView.as_view(), name='contact'),
    # path('products/index/<int:product_id>', views.index, name='index'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)