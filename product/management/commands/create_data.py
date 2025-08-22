import requests
from django.utils.text import slugify
from django.core.management.base import BaseCommand
from product.models import Category, Product

class Command(BaseCommand):
    def handle(self, *args, **options):
        print('creating data.........')
        response = requests.get('https://fakestoreapi.com/products').json()

        for product in response:
            category, _ = Category.objects.get_or_create(
                title=product['category'],
                slug=slugify(product['category']),
                defaults={'featured': True}
            )

            slug = slugify(product['title'])

            # Use update_or_create to avoid duplicates and update if exists
            Product.objects.update_or_create(
                slug=slug,
                defaults={
                    'category': category,
                    'title': product['title'],
                    'price': product['price'],
                    'thumbnail': product['image'],
                    'description': product['description']
                }
            )
        print("inserted complete....")
