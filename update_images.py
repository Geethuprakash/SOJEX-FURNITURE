
import os
import shutil
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnitureProject.settings')
django.setup()

from shop.models import Category, Product

# Paths
ARTIFACT_DIR = r'C:\Users\Geethika\.gemini\antigravity\brain\6f554272-5f05-4014-a75d-cf4d8f776afd'
MEDIA_ROOT = r'c:\Users\Geethika\Desktop\FURNITURE\media'

# Image Mappings (Filename in artifact dir -> (Model, Name/Slug))
MAPPINGS = [
    ('sofa_category_bg_1773513804138.png', 'Category', 'sofa'),
    ('sofa_category_bg_1773513804138.png', 'Product', 'wooden-sofa-set-311'),
    
    ('hd_modern_sofa_interior_1773511845868.png', 'Category', 'chair'),
    ('hd_modern_sofa_interior_1773511845868.png', 'Product', 'recliner-sofa-chair'),
    
    ('furniture_chair_table_1773511612600.png', 'Category', 'table'),
    ('furniture_chair_table_1773511612600.png', 'Product', 'wooden-coffee-table'),
    
    ('media__1773508866436.png', 'Category', 'bed'),
    ('media__1773508866436.png', 'Product', 'wooden-cot-bed'),
    
    ('media__1773511787321.png', 'Category', 'table'), # Already set category table, but can use for product
    ('media__1773511787321.png', 'Product', 'teak-wood-dining-table-6-seater'),
    
    ('media__1773511530419.png', 'Category', 'cabinet'),
    ('media__1773511530419.png', 'Product', 'tv-unit-cabinet'),
    
    ('media__1773511094418.png', 'Category', 'cupboard'),
    ('media__1773511094418.png', 'Product', 'wooden-wardrobe-3-door'),
    
    ('media__1773510539200.png', 'Category', 'shelf'),
    ('media__1773510539200.png', 'Product', 'wooden-bookshelf'),
    
    ('media__1773509673882.png', 'Product', 'office-study-table'),
    ('media__1773507913234.png', 'Product', 'dressing-table-with-mirror'),
]

def setup_images():
    if not os.path.exists(os.path.join(MEDIA_ROOT, 'products')):
        os.makedirs(os.path.join(MEDIA_ROOT, 'products'))
    if not os.path.exists(os.path.join(MEDIA_ROOT, 'categories')):
        os.makedirs(os.path.join(MEDIA_ROOT, 'categories'))

    for filename, model_type, slug_or_name in MAPPINGS:
        src = os.path.join(ARTIFACT_DIR, filename)
        if not os.path.exists(src):
            print(f"File not found: {src}")
            continue
            
        if model_type == 'Category':
            dest_dir = 'categories'
            try:
                obj = Category.objects.get(slug=slug_or_name)
            except Category.DoesNotExist:
                print(f"Category not found: {slug_or_name}")
                continue
        else:
            dest_dir = 'products'
            # Try to get by partial name match if slug feels risky
            obj = Product.objects.filter(slug__icontains=slug_or_name).first()
            if not obj:
                print(f"Product not found: {slug_or_name}")
                continue

        dest_filename = f"{model_type.lower()}_{obj.id}_{filename.split('_')[0]}.png"
        dest_path = os.path.join(MEDIA_ROOT, dest_dir, dest_filename)
        
        shutil.copy2(src, dest_path)
        
        # In Django, the field stores the relative path from MEDIA_ROOT
        obj.image = f"{dest_dir}/{dest_filename}"
        obj.save()
        print(f"Updated {model_type} {obj.name} with {dest_filename}")

if __name__ == "__main__":
    setup_images()
