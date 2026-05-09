
import os
import django
from decimal import Decimal

# Bootstrap Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnitureProject.settings')
django.setup()

from shop.models import Category, Product

def populate():
    print("▶ Creating categories...")
    categories_data = [
        {'name': 'Sofa', 'icon': 'fas fa-couch', 'description': 'Premium sofa sets'},
        {'name': 'Table', 'icon': 'fas fa-table', 'description': 'Wooden tables'},
        {'name': 'Bed', 'icon': 'fas fa-bed', 'description': 'Comfortable beds'},
        {'name': 'Chair', 'icon': 'fas fa-chair', 'description': 'Relaxing chairs'},
        {'name': 'Cupboard', 'icon': 'fas fa-door-open', 'description': 'Sturdy wardrobes'},
        {'name': 'Cabinet', 'icon': 'fas fa-tv', 'description': 'TV and storage cabinets'},
        {'name': 'Shelf', 'icon': 'fas fa-book', 'description': 'Organized bookshelves'},
    ]
    
    categories = {}
    for data in categories_data:
        cat, created = Category.objects.get_or_create(name=data['name'], defaults=data)
        categories[data['name']] = cat
        print(f"  {'✅ Created' if created else 'ℹ️  Exists'}: {cat.name}")

    print("\n▶ Creating products...")
    products_data = [
        {'name': 'Wooden Sofa Set (3+1+1)', 'category': 'Sofa', 'price': 28000, 
         'description': 'High-quality wooden sofa set in 3+1+1 configuration. Durable and stylish.'},
        {'name': 'Teak Wood Dining Table (6 Seater)', 'category': 'Table', 'price': 32000, 
         'description': 'Premium teak wood dining table with 6 matching chairs. Perfect for family meals.'},
        {'name': 'Wooden Cot Bed', 'category': 'Bed', 'price': 18000, 
         'description': 'Solid wood cot bed for a restful sleep. Sturdy construction.'},
        {'name': 'Recliner Sofa Chair', 'category': 'Chair', 'price': 15000, 
         'description': 'Comfortable recliner chair for relaxation. Ergonomic design.'},
        {'name': 'Office Study Table', 'category': 'Table', 'price': 7500, 
         'description': 'Functional office study table with storage drawers. Ideal for work or study.'},
        {'name': 'Wooden Wardrobe (3 Door)', 'category': 'Cupboard', 'price': 25000, 
         'description': 'Spacious 3-door wooden wardrobe for organized storage of clothes.'},
        {'name': 'TV Unit Cabinet', 'category': 'Cabinet', 'price': 12000, 
         'description': 'Modern TV unit cabinet with ample storage for media devices.'},
        {'name': 'Wooden Coffee Table', 'category': 'Table', 'price': 6000, 
         'description': 'Elegant wooden coffee table for your living room.'},
        {'name': 'Dressing Table with Mirror', 'category': 'Table', 'price': 9500, 
         'description': 'Stylish dressing table with a large mirror and storage.'},
        {'name': 'Wooden Bookshelf', 'category': 'Shelf', 'price': 8000, 
         'description': 'Durable wooden bookshelf for your personal library.'},
    ]

    for data in products_data:
        cat_name = data.pop('category')
        cat = categories[cat_name]
        prod, created = Product.objects.get_or_create(
            name=data['name'],
            defaults={
                'category': cat,
                'description': data['description'],
                'price': Decimal(str(data['price'])),
                'stock_quantity': 10,
                'is_featured': True
            }
        )
        print(f"  {'✅ Created' if created else 'ℹ️  Exists'}: {prod.name}")

    print("\n✅ Population complete!")

if __name__ == "__main__":
    populate()
