import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnitureProject.settings')
django.setup()

from shop.models import Category

try:
    category = Category.objects.get(name='Dressing Table')
    # Let's use 'fas fa-window-maximize' which is free in FontAwesome 6 and mimics a mirror outline well.
    category.icon = 'fas fa-window-maximize'
    category.save()
    print("Dressing Table icon updated to 'fas fa-window-maximize'")
except Category.DoesNotExist:
    print("Dressing Table category not found.")
except Exception as e:
    print(f"Error: {e}")
