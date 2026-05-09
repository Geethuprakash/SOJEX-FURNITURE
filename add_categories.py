import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnitureProject.settings')
django.setup()

from shop.models import Category
from django.utils.text import slugify

new_categories = [
    ("Dining Set", "fas fa-utensils"),
    ("Coffee Table", "fas fa-mug-hot"),
    ("TV Unit", "fas fa-tv"),
    ("Wardrobe", "fas fa-archive"),
    ("Office Desk", "fas fa-briefcase"),
    ("Study Table", "fas fa-book-open"),
    ("Recliner Chair", "fas fa-couch"),
    ("Shoe Rack", "fas fa-shoe-prints"),
    ("Dressing Table", "fas fa-mirror")
]

for name, icon in new_categories:
    category, created = Category.objects.get_or_create(
        name=name,
        defaults={'icon': icon, 'slug': slugify(name)}
    )
    if created:
        print(f"Added category: {name}")
    else:
        print(f"Category {name} already exists.")

print("All done!")
