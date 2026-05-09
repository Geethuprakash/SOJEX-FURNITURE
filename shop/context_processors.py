from .models import Category, SiteSettings, Product, Enquiry, Review


def nav_categories(request):
    """Inject categories into all templates for the navbar dropdown."""
    return {
        'nav_categories': Category.objects.all()[:10]
    }


def site_settings(request):
    """Inject global site settings."""
    settings = SiteSettings.objects.first()
    if not settings:
        # Create a default if it doesn't exist
        settings = SiteSettings.objects.create()
    return {
        'site_settings': settings
    }


def admin_stats(request):
    """Inject stats for the custom admin dashboard."""
    if request.path.startswith('/admin/'):
        return {
            'total_products': Product.objects.count(),
            'total_enquiries': Enquiry.objects.count(),
            'low_stock_count': Product.objects.filter(stock_quantity__lt=5, stock_quantity__gt=0).count(),
            'new_reviews_count': Review.objects.all().count(), # Simplified
        }
    return {}


def cart_count(request):
    """Inject cart item count for navbar badge."""
    if request.user.is_authenticated:
        from .models import Cart
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return {'cart_count': cart.item_count}
    return {'cart_count': 0}
