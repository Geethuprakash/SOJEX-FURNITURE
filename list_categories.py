import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnitureProject.settings')
django.setup()

from shop.models import Category

with open('category_output.txt', 'w') as f:
    f.write("Categories and Icons:\n")
    for c in Category.objects.all():
        f.write(f"Name: {c.name}, Icon: '{c.icon}'\n")
        
print("Done writing to category_output.txt")
