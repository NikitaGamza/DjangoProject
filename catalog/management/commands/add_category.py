from django.core.management.base import BaseCommand
from catalog.models import Product, Category

class Command(BaseCommand):
    help = "Add a category to the database"

    def handle(self, *args, **options):
        category, _ = Category.objects.get_or_create(title="phones", description="Phones category")

        products = [
            {
                'title': 'Samsung',
                'description': 'Samsung A32',
                'picture': 'phones.png',
                'category': category,
                'price': 200.00,
            },
            {
                'title': 'Sony',
                'description': 'Sony Experia',
                'picture': 'phones.png',
                'category': category,
                'price': 150.00,
            },
        ]

        for product_data in products:
            product, created = Product.objects.get_or_create(**product_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created the product: {product.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Product already exist: {product.title}'))