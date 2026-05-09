
from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.db.models import Sum, Count
from .models import Category, Product, ProductImage, Enquiry, Review, SiteSettings, Wishlist, Order, OrderItem, Cart, CartItem, Profile
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# Customize User Admin to Remove Permissions Tab/Section
admin.site.unregister(User)

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    # Also remove permissions from the list display if any, although default has none

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'city', 'pincode')
    search_fields = ('user__username', 'user__email', 'phone', 'city')





@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'name', 'icon', 'product_count', 'created_at', 'edit_link')
    list_editable = ('icon',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    actions = None

    def edit_link(self, obj):
        return mark_safe(f'<a href="/admin/shop/category/{obj.id}/change/" class="btn btn-xs btn-warning" style="padding:2px 8px; font-size:11px; font-weight:600; border-radius:4px;"><i class="fas fa-edit me-1"></i>Edit</a>')
    edit_link.short_description = 'Actions'

    def image_thumbnail(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="width:50px;height:50px;object-fit:cover;border-radius:50%;border:2px solid #f9a825;" />')
        return mark_safe('<span style="color:#888;">No Image</span>')
    image_thumbnail.short_description = 'Image'

    def product_count(self, obj):
        count = obj.products.count()
        return mark_safe(f'<strong style="color:#f9a825;">{count}</strong>')
    product_count.short_description = 'Products'


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3
    fields = ('image', 'image_preview')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height: 100px; border-radius: 8px;" />')
        return "No preview"
    image_preview.short_description = 'Preview'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'name', 'category', 'price_display', 'stock_quantity', 'stock_badge', 'is_featured', 'date_added', 'edit_link')
    list_filter = ('category', 'is_featured', 'date_added')
    search_fields = ('name', 'description')
    list_editable = ('stock_quantity', 'is_featured', 'category')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('date_added', 'date_updated', 'image_preview')
    list_per_page = 20
    inlines = [ProductImageInline]

    fieldsets = (
        ('Product Information', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'stock_quantity', 'is_featured')
        }),
        ('Media', {
            'fields': ('image', 'image_preview')
        }),
        ('Timestamps', {
            'fields': ('date_added', 'date_updated'),
            'classes': ('collapse',)
        }),
    )

    def image_thumbnail(self, obj):
        if obj.image:
            return mark_safe(
                f'<img src="{obj.image.url}" style="width:60px;height:45px;object-fit:cover;border-radius:6px;border:2px solid #f9a825;" />'
            )
        return mark_safe('<span style="color:#888;">No Image</span>')
    image_thumbnail.short_description = 'Photo'

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(
                f'<img src="{obj.image.url}" style="max-width:300px;border-radius:10px;" />'
            )
        return "No image uploaded"
    image_preview.short_description = 'Image Preview'

    def price_display(self, obj):
        return mark_safe(f'₹ {obj.price:,.2f}')
    price_display.short_description = 'Price'
    price_display.admin_order_field = 'price'

    def stock_badge(self, obj):
        colors = {'In Stock': '#27ae60', 'Low Stock': '#f39c12', 'Out of Stock': '#e74c3c'}
        status = obj.stock_status
        color = colors.get(status, '#888')
        return mark_safe(
            f'<span style="padding:3px 8px;border-radius:12px;background:{color};color:white;font-size:11px;font-weight:600;">{status}</span>'
        )
    stock_badge.short_description = 'Status'

    def edit_link(self, obj):
        return mark_safe(f'<a href="/admin/shop/product/{obj.id}/change/" class="btn btn-xs btn-warning" style="padding:2px 8px; font-size:11px; font-weight:600; border-radius:4px;"><i class="fas fa-edit me-1"></i>Edit</a>')
    edit_link.short_description = 'Actions'


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'product', 'status_badge', 'date_submitted', 'edit_link', 'reply_button', 'done_button', 'cancel_button')
    list_filter = ('status', 'date_submitted')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('name', 'email', 'phone', 'product', 'message', 'date_submitted')
    list_per_page = 20
    actions = ['mark_as_read', 'mark_as_replied']

    @admin.action(description='Mark selected Enquiries as Read')
    def mark_as_read(self, request, queryset):
        updated = queryset.update(status='read')
        self.message_user(request, f"{updated} enquiries marked as read.")

    @admin.action(description='Mark selected Enquiries as Replied')
    def mark_as_replied(self, request, queryset):
        updated = queryset.update(status='replied')
        self.message_user(request, f"{updated} enquiries marked as replied.")

    def edit_link(self, obj):
        return mark_safe(f'<a href="/admin/shop/enquiry/{obj.id}/change/" class="btn btn-xs btn-warning" style="padding:2px 8px; font-size:11px; font-weight:600; border-radius:4px;"><i class="fas fa-edit me-1"></i>Edit</a>')
    edit_link.short_description = 'Edit'

    def reply_button(self, obj):
        import urllib.parse
        subject = f"Reply regarding your enquiry at SOJEX Furniture"
        if obj.product:
            subject += f" for {obj.product.name}"
        gmail_link = f"https://mail.google.com/mail/?view=cm&fs=1&to={obj.email}&su={urllib.parse.quote(subject)}"
        return mark_safe(
            f'<a href="{gmail_link}" target="_blank" '
            f'style="padding:3px 12px; font-size:11px; font-weight:700; border-radius:5px; '
            f'background:#17a2b8; color:white; border:none; text-decoration:none; display:inline-flex; align-items:center; gap:4px;">'
            f'<i class="fas fa-reply"></i> Reply (Gmail)</a>'
        )
    reply_button.short_description = 'Reply (Gmail)'


    def done_button(self, obj):
        """Quick green Done button — marks enquiry as Replied instantly."""
        if obj.status == 'replied':
            return mark_safe('<span style="color:#27ae60; font-weight:700; font-size:13px;">✔ Done</span>')
        url = f"/enquiry-status/{obj.id}/replied/"
        return mark_safe(
            f'<a href="{url}" style="padding:3px 12px; font-size:11px; font-weight:700; border-radius:5px; '
            f'background:#27ae60; color:white; text-decoration:none; border:none;">'
            f'✔ Done</a>'
        )
    done_button.short_description = 'Done'

    def cancel_button(self, obj):
        """Quick red Cancel button — marks enquiry as Read (dismissed)."""
        if obj.status == 'read':
            return mark_safe('<span style="color:#e74c3c; font-weight:700; font-size:13px;">✘ Cancelled</span>')
        url = f"/enquiry-status/{obj.id}/read/"
        return mark_safe(
            f'<a href="{url}" style="padding:3px 12px; font-size:11px; font-weight:700; border-radius:5px; '
            f'background:#e74c3c; color:white; text-decoration:none; border:none;">'
            f'✘ Cancel</a>'
        )
    cancel_button.short_description = 'Cancel'

    def status_badge(self, obj):
        colors = {'new': '#e74c3c', 'read': '#3498db', 'replied': '#27ae60'}
        labels = {'new': '🔴 New', 'read': '🔵 Read', 'replied': '🟢 Replied'}
        color = colors.get(obj.status, '#888')
        label = labels.get(obj.status, obj.status)
        return mark_safe(
            f'<span style="padding:3px 10px;border-radius:12px;background:{color};color:white;font-size:11px;font-weight:600;">{label}</span>'
        )
    status_badge.short_description = 'Status'

    def has_add_permission(self, request):
        return False  # Enquiries are customer-generated only


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'name', 'rating', 'comment', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('name', 'comment')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'price', 'quantity', 'subtotal')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'total_amount_display', 'status', 'status_badge', 'razorpay_order_id', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('id', 'full_name', 'email', 'phone', 'razorpay_order_id')
    list_editable = ('status',)
    readonly_fields = ('user', 'total_amount', 'razorpay_order_id', 'razorpay_payment_id', 'razorpay_signature', 'created_at', 'updated_at')
    inlines = [OrderItemInline]
    list_per_page = 20

    def total_amount_display(self, obj):
        return mark_safe(f'<strong style="color:#27ae60;">₹ {obj.total_amount:,.2f}</strong>')
    total_amount_display.short_description = 'Total'

    def status_badge(self, obj):
        colors = {
            'pending': '#f39c12',
            'paid': '#2ecc71',
            'success': '#27ae60', # Confirmed
            'processing': '#3498db',
            'shipped': '#9b59b6',
            'delivered': '#1abc9c',
            'cancelled': '#e74c3c'
        }
        color = colors.get(obj.status, '#888')
        return mark_safe(
            f'<span style="padding:4px 12px; border-radius:15px; background:{color}; color:white; font-size:11px; font-weight:700; text-transform:uppercase;">{obj.get_status_display()}</span>'
        )
    status_badge.short_description = 'Status'


# Cart model registration removed

# @admin.register(SiteSettings)
# class SiteSettingsAdmin(admin.ModelAdmin):
#     list_display = ('shop_name', 'contact_email', 'contact_phone', 'working_hours')
#     actions = ['reset_contact_info', 'clear_social_links']
# 
#     @admin.action(description='Reset to Default Contact Info')
#     def reset_contact_info(self, request, queryset):
#         updated = queryset.update(
#             contact_email="contact@sojex.com",
#             contact_phone="+91 99956 08380",
#             address="Muzhappilangad, Kannur, Kerala - 670662"
#         )
#         self.message_user(request, f"Contact info reset for {updated} shop(s).")
# 
#     @admin.action(description='Clear all Social Media Links')
#     def clear_social_links(self, request, queryset):
#         updated = queryset.update(
#             facebook_url="",
#             instagram_url="",
#             twitter_url="",
#             youtube_url=""
#         )
#         self.message_user(request, f"Social links cleared for {updated} shop(s).")
# 
#     def has_add_permission(self, request):
#         return not SiteSettings.objects.exists()

# Customize the admin site header
admin.site.site_header = "SOJEX Furniture - Admin Panel"
admin.site.site_title = "SOJEX Admin"
admin.site.index_title = "Shop Management Dashboard"

# Override Admin Index for Custom Dashboard Stats
from django.contrib.admin.views.decorators import staff_member_required

original_index = admin.site.index

def custom_admin_index(request, extra_context=None):
    from shop.models import Product, Order, Enquiry, Review
    from django.contrib.auth.models import User

    extra_context = extra_context or {}
    extra_context.update({
        'total_products': Product.objects.count(),
        'total_orders': Order.objects.count(),
        'total_users': User.objects.count(),
        'total_enquiries': Enquiry.objects.count(),
        'low_stock_count': Product.objects.filter(stock_quantity__lt=5).count(),
        'new_reviews_count': Review.objects.count(),
    })
    return original_index(request, extra_context)

admin.site.index = custom_admin_index
