"""
populate_db.py
==============
Run this script to create sample data for the SOJEX Furniture shop.
It creates:
  - Admin user (username: admin, password: admin123)
  - 7 furniture categories
  - 21 sample products (3 per category)

Usage:
    python populate_db.py
"""

import os
import sys
import django

# Bootstrap Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnitureProject.settings')
django.setup()

from django.contrib.auth.models import User
from shop.models import Category, Product, Enquiry
from decimal import Decimal


def create_admin():
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@sojex.in', 'admin123')
        print("✅ Admin user created  →  username: admin  |  password: admin123")
    else:
        print("ℹ️  Admin user already exists.")


def create_categories():
    cats_data = [
        {'name': 'Sofa',      'icon': 'fas fa-couch',          'description': 'Comfortable sofas and sectionals for your living room'},
        {'name': 'Bed',       'icon': 'fas fa-bed',             'description': 'Premium beds and bed frames for restful nights'},
        {'name': 'Table',     'icon': 'fas fa-table',           'description': 'Dining tables, coffee tables, and side tables'},
        {'name': 'Chair',     'icon': 'fas fa-chair',           'description': 'Stylish chairs for dining, office, and relaxation'},
        {'name': 'Cupboard',  'icon': 'fas fa-door-open',       'description': 'Wardrobes and storage cupboards'},
        {'name': 'Bookshelf', 'icon': 'fas fa-book',            'description': 'Elegant bookshelves and display units'},
        {'name': 'TV Unit',   'icon': 'fas fa-tv',              'description': 'Modern TV cabinets and entertainment units'},
    ]
    categories = {}
    for data in cats_data:
        cat, created = Category.objects.get_or_create(name=data['name'], defaults=data)
        categories[data['name']] = cat
        status = "✅ Created" if created else "ℹ️  Exists"
        print(f"  {status}: Category '{data['name']}'")
    return categories


def create_products(categories):
    products_data = [
        # ── Sofa ──────────────────────────────────────────────
        {
            'category': 'Sofa', 'name': 'Luxe 3-Seater Sofa',
            'description': 'Premium velvet upholstered 3-seater sofa with solid wood legs. Perfect for modern living rooms. Features high-density foam cushioning for maximum comfort.',
            'price': Decimal('28999'), 'stock_quantity': 12, 'is_featured': True,
        },
        {
            'category': 'Sofa', 'name': 'L-Shape Corner Sofa',
            'description': 'Spacious L-shaped sectional sofa ideal for large living rooms. Microfiber fabric, removable cushion covers. Includes 2 throw pillows.',
            'price': Decimal('54990'), 'stock_quantity': 6, 'is_featured': True,
        },
        {
            'category': 'Sofa', 'name': 'Royal Recliner Sofa',
            'description': 'Electric recliner sofa with USB charging ports and cup holders. Leather upholstery with memory foam seating. 2+1 configuration available.',
            'price': Decimal('45000'), 'stock_quantity': 4, 'is_featured': False,
        },

        # ── Bed ───────────────────────────────────────────────
        {
            'category': 'Bed', 'name': 'King Size Platform Bed',
            'description': 'Solid sheesham wood king size bed with hydraulic storage. Modern platform design with upholstered headboard. Includes slat base. Size: 180x200cm.',
            'price': Decimal('32500'), 'stock_quantity': 8, 'is_featured': True,
        },
        {
            'category': 'Bed', 'name': 'Queen Bed with Storage',
            'description': 'Queen size bed with 4 large hydraulic storage drawers below. Walnut finish with soft-close mechanism. Headboard with LED lighting.',
            'price': Decimal('22999'), 'stock_quantity': 15, 'is_featured': False,
        },
        {
            'category': 'Bed', 'name': 'Kids Bunk Bed',
            'description': 'Sturdy MDF bunk bed with safety rails and built-in ladder. Fun design for kids. Supports up to 150kg per bunk. Available in white and oak.',
            'price': Decimal('16500'), 'stock_quantity': 10, 'is_featured': False,
        },

        # ── Table ─────────────────────────────────────────────
        {
            'category': 'Table', 'name': '6-Seater Dining Table Set',
            'description': 'Premium teak wood dining table with 6 cushioned chairs. Extendable top can seat up to 8 guests. Durable lacquer finish. Chairs: padded back rest.',
            'price': Decimal('38000'), 'stock_quantity': 5, 'is_featured': True,
        },
        {
            'category': 'Table', 'name': 'Glass Coffee Table',
            'description': 'Modern centre table with tempered glass top and stainless steel legs. Two-tier storage shelf. Dimensions: 120x60x45cm. Easy to clean.',
            'price': Decimal('8999'), 'stock_quantity': 20, 'is_featured': False,
        },
        {
            'category': 'Table', 'name': 'Study & Work Desk',
            'description': 'Ergonomic work-from-home desk with cable management and keyboard tray. Solid MDF with anti-scratch surface. 3 drawers for storage.',
            'price': Decimal('11500'), 'stock_quantity': 18, 'is_featured': False,
        },

        # ── Chair ─────────────────────────────────────────────
        {
            'category': 'Chair', 'name': 'Ergonomic Office Chair',
            'description': 'High-back mesh office chair with lumbar support and adjustable armrests. 5-star base with 360° swivel and height adjustment. Breathable mesh back.',
            'price': Decimal('9500'), 'stock_quantity': 25, 'is_featured': True,
        },
        {
            'category': 'Chair', 'name': 'Accent Armchair',
            'description': 'Elegant velvet accent armchair with solid wood legs. Perfect for reading corners and bedrooms. Available in emerald green, navy blue, and mustard.',
            'price': Decimal('13999'), 'stock_quantity': 9, 'is_featured': False,
        },
        {
            'category': 'Chair', 'name': 'Dining Chair Set of 4',
            'description': 'Set of 4 modern dining chairs with cushioned seats and chrome legs. Stackable design for easy storage. Weight capacity: 120kg per chair.',
            'price': Decimal('12000'), 'stock_quantity': 11, 'is_featured': False,
        },

        # ── Cupboard ──────────────────────────────────────────
        {
            'category': 'Cupboard', 'name': '4-Door Sliding Wardrobe',
            'description': 'Premium 4-door sliding wardrobe with mirror panels and internal LED lighting. Includes hanging rods, shelves, and drawers. Size: 240x60x240cm.',
            'price': Decimal('35000'), 'stock_quantity': 6, 'is_featured': True,
        },
        {
            'category': 'Cupboard', 'name': '2-Door Wooden Almirah',
            'description': 'Traditional wooden almirah with 2 paned doors and full-length mirror. Ample storage with multiple shelves and a locker. Solid sheesham wood.',
            'price': Decimal('18500'), 'stock_quantity': 10, 'is_featured': False,
        },
        {
            'category': 'Cupboard', 'name': 'Kitchen Cabinet Set',
            'description': 'Modular kitchen cabinet set with soft-close hinges and anti-termite treatment. Includes overhead cabinets and base units. Granite finish laminate.',
            'price': Decimal('48000'), 'stock_quantity': 3, 'is_featured': False,
        },

        # ── Bookshelf ─────────────────────────────────────────
        {
            'category': 'Bookshelf', 'name': '5-Tier Display Bookshelf',
            'description': 'Modern open-back bookshelf with 5 adjustable shelves. Powder-coated steel frame with MDF shelving. Ideal for books, plants, and decor.',
            'price': Decimal('7500'), 'stock_quantity': 22, 'is_featured': False,
        },
        {
            'category': 'Bookshelf', 'name': 'Ladder-Style Shelf Unit',
            'description': 'Trendy leaning ladder bookshelf with 4 progressively wider shelves. Bamboo construction, eco-friendly. No wall fixing needed.',
            'price': Decimal('4999'), 'stock_quantity': 30, 'is_featured': False,
        },
        {
            'category': 'Bookshelf', 'name': 'Wall-Mounted Floating Shelves',
            'description': 'Set of 3 floating wall shelves in different lengths. Easy DIY installation with all hardware included. Supports up to 20kg per shelf.',
            'price': Decimal('3200'), 'stock_quantity': 40, 'is_featured': False,
        },

        # ── TV Unit ───────────────────────────────────────────
        {
            'category': 'TV Unit', 'name': 'Modern TV Console 180cm',
            'description': 'Long low-profile TV console with sliding barn doors and cable management cutouts. Supports TVs up to 75 inches. Walnut and white two-tone finish.',
            'price': Decimal('14999'), 'stock_quantity': 14, 'is_featured': True,
        },
        {
            'category': 'TV Unit', 'name': 'Wall-Mounted TV Panel',
            'description': 'Full wall TV panel with LED backlight and storage shelves. Custom installation available. Includes storage cabinets, display niches, and integrated lighting.',
            'price': Decimal('29500'), 'stock_quantity': 7, 'is_featured': False,
        },
        {
            'category': 'TV Unit', 'name': 'Compact TV Stand with Wheels',
            'description': 'Mobile TV stand on locking castors. Fits TVs 32-55 inches. Two glass shelves for media devices. Tempered safety glass with chrome finish.',
            'price': Decimal('5800'), 'stock_quantity': 16, 'is_featured': False,
        },
    ]

    for data in products_data:
        cat_name = data.pop('category')
        cat = categories[cat_name]
        product, created = Product.objects.get_or_create(
            name=data['name'],
            defaults={**data, 'category': cat}
        )
        status = "✅ Created" if created else "ℹ️  Exists"
        print(f"  {status}: Product '{data['name']}'")


def main():
    print("\n🪑  SOJEX Furniture — Populating Database\n" + "=" * 45)
    print("\n▶ Creating admin user...")
    create_admin()

    print("\n▶ Creating categories...")
    categories = create_categories()

    print("\n▶ Creating products...")
    create_products(categories)

    print("\n" + "=" * 45)
    print("✅  Database populated successfully!\n")
    print("🌐  Website:       http://127.0.0.1:8000/")
    print("🔒  Admin Panel:   http://127.0.0.1:8000/admin/")
    print("👤  Admin Login:   username=admin  |  password=admin123")
    print("=" * 45 + "\n")


if __name__ == '__main__':
    main()
