
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q, Sum, Count
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .models import Category, Product, Enquiry, Review, Wishlist, Cart, CartItem, Order, OrderItem, Profile
from django.contrib.auth import login
from .forms import EnquiryForm, ReviewForm, CheckoutForm, UserRegistrationForm, UserUpdateForm, ProfileUpdateForm
import razorpay
from django.views.decorators.csrf import csrf_exempt


# Initialize Razorpay client
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

# ... (existing home, product_list, product_detail, etc. stay the same but I'll add the new ones below)

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'shop/cart.html', {'cart': cart})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, item_created = CartItem.objects.get_or_create(cart=cart, product=product)
    
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f"{product.name} added to cart.")
    return redirect('cart')


@login_required
def update_cart(request, item_id, action):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    if action == 'increment':
        cart_item.quantity += 1
        cart_item.save()
    elif action == 'decrement':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    elif action == 'remove':
        cart_item.delete()
    
    return redirect('cart')


@login_required
def checkout_view(request):
    cart = get_object_or_404(Cart, user=request.user)
    if cart.item_count == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect('product_list')
        
    initial_data = {}
    if request.user.is_authenticated:
        # Pre-fill data from user profile if it exists
        user = request.user
        initial_data = {
            'full_name': f"{user.first_name} {user.last_name}".strip() or user.username,
            'email': user.email,
        }
        try:
            profile = user.profile
            initial_data.update({
                'phone': profile.phone,
                'address': profile.address,
                'city': profile.city,
                'pincode': profile.pincode,
            })
        except:
            pass

    form = CheckoutForm(initial=initial_data)
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create Order
            order = Order.objects.create(
                user=request.user,
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
                city=form.cleaned_data['city'],
                pincode=form.cleaned_data['pincode'],
                total_amount=cart.total_price,
                payment_method=form.cleaned_data.get('payment_method', 'razorpay')
            )
            # Set estimated delivery date
            order.estimated_delivery = order.calculate_delivery_date()
            order.save()
            
            # Create Order Items
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    price=item.product.price,
                    quantity=item.quantity
                )
            
            if order.payment_method == 'cod':
                # Mark as confirmed (success) for COD
                order.status = 'success'
                order.save()
                # Clear Cart
                CartItem.objects.filter(cart__user=request.user).delete()
                messages.success(request, f"Order #{order.id} placed successfully with Cash on Delivery!")
                return render(request, 'shop/order_success.html', {'order': order})

            # Create Razorpay Order
            data = {
                "amount": int(order.total_amount * 100), # Amount in paise
                "currency": "INR",
                "receipt": f"order_{order.id}",
                "payment_capture": "1"
            }
            
            context = {
                'order': order,
                'amount': data['amount'],
                'shop_name': settings.JAZZMIN_SETTINGS.get('site_header', 'SOJEX Furniture')
            }

            try:
                # Try real Razorpay Order
                razorpay_order = client.order.create(data=data)
                order.razorpay_order_id = razorpay_order['id']
                order.save()
                
                context.update({
                    'razorpay_order_id': razorpay_order['id'],
                    'razorpay_key_id': settings.RAZORPAY_KEY_ID,
                    'demo_mode': False
                })
            except Exception as e:
                # Fallback to Demo Mode if keys are invalid or API fails
                mock_id = f"mock_order_{order.id}"
                order.razorpay_order_id = mock_id
                order.save()
                
                context.update({
                    'razorpay_order_id': mock_id,
                    'razorpay_key_id': 'rzp_test_demo_mode',
                    'demo_mode': True,
                    'error_msg': str(e)
                })
                messages.warning(request, "Note: Using Demo Mode because Razorpay keys are not configured.")
            
            return render(request, 'shop/payment.html', context)

    return render(request, 'shop/checkout.html', {'form': form, 'cart': cart})


@login_required
def initiate_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    if order.status != 'pending':
        messages.info(request, "This order is already processed.")
        return redirect('order_detail', order_id=order.id)
        
    if order.payment_method != 'razorpay':
        messages.warning(request, "This order is not for online payment.")
        return redirect('order_detail', order_id=order.id)

    # Razorpay Order Data
    data = {
        "amount": int(order.total_amount * 100), # Amount in paise
        "currency": "INR",
        "receipt": f"order_{order.id}",
        "payment_capture": "1"
    }
    
    context = {
        'order': order,
        'amount': data['amount'],
        'shop_name': settings.JAZZMIN_SETTINGS.get('site_header', 'SOJEX Furniture')
    }

    try:
        # Check if we already have an order id, otherwise create one
        if not order.razorpay_order_id or order.razorpay_order_id.startswith('mock_'):
            razorpay_order = client.order.create(data=data)
            order.razorpay_order_id = razorpay_order['id']
            order.save()
        
        context.update({
            'razorpay_order_id': order.razorpay_order_id,
            'razorpay_key_id': settings.RAZORPAY_KEY_ID,
            'demo_mode': False
        })
    except Exception as e:
        # Fallback to Demo Mode
        mock_id = f"mock_order_{order.id}"
        if not order.razorpay_order_id:
            order.razorpay_order_id = mock_id
            order.save()
            
        context.update({
            'razorpay_order_id': order.razorpay_order_id,
            'razorpay_key_id': 'rzp_test_demo_mode',
            'demo_mode': True,
            'error_msg': str(e)
        })
        messages.warning(request, "Note: Using Demo Mode because Razorpay keys are not configured.")
    
    return render(request, 'shop/payment.html', context)


@csrf_exempt
def verify_payment(request):
    if request.method == "POST":
        try:
            # Check if it's the signature verification from Razorpay
            razorpay_order_id = request.POST.get('razorpay_order_id')
            
            # MOCK/DEMO BYPASS
            is_mock = razorpay_order_id and razorpay_order_id.startswith('mock_order_')
            
            if not is_mock:
                params_dict = {
                    'razorpay_order_id': razorpay_order_id,
                    'razorpay_payment_id': request.POST.get('razorpay_payment_id'),
                    'razorpay_signature': request.POST.get('razorpay_signature')
                }
                client.utility.verify_payment_signature(params_dict)
            
            # If verification is successful (or bypassed for mock)
            order = Order.objects.get(razorpay_order_id=razorpay_order_id)
            order.status = 'paid'
            order.razorpay_payment_id = request.POST.get('razorpay_payment_id')
            order.razorpay_signature = request.POST.get('razorpay_signature')
            order.save()
            
            # Clear Cart
            CartItem.objects.filter(cart__user=order.user).delete()
            
            # Stock reduction is now handled automatically in order.save()
            # on lines above or as part of order setup.
            
            return render(request, 'shop/order_success.html', {'order': order})
            
        except Exception as e:
            return render(request, 'shop/payment_failed.html', {'error': str(e)})
            
    return redirect('home')


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'shop/order_list.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'shop/order_detail.html', {'order': order})


@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, f'Your profile has been updated!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'shop/profile.html', context)


# --- Keep existing views below ---
def home(request):
    featured = Product.objects.filter(is_featured=True)[:8]
    latest = Product.objects.all().order_by('-date_added')[:6]
    categories = Category.objects.all()
    
    wishlist_product_ids = []
    if request.user.is_authenticated:
        wishlist_product_ids = Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
    
    context = {
        'featured_products': featured,
        'latest_products': latest,
        'categories': categories,
        'wishlist_product_ids': wishlist_product_ids,
    }
    return render(request, 'shop/home.html', context)


def product_list(request):
    category_slug = request.GET.get('category')
    categories = Category.objects.all()
    products = Product.objects.all()
    
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=selected_category)
        
    wishlist_product_ids = []
    if request.user.is_authenticated:
        wishlist_product_ids = Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
    
    context = {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
        'wishlist_product_ids': wishlist_product_ids,
    }
    return render(request, 'shop/product_list.html', context)


def product_detail(request, slug):
    """Individual product detail page with enquiry form."""
    product = get_object_or_404(Product, slug=slug)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    initial_data = {'product': product}
    if request.user.is_authenticated:
        user = request.user
        initial_data.update({
            'name': f"{user.first_name} {user.last_name}".strip() or user.username,
            'email': user.email,
        })
        try:
            initial_data['phone'] = user.profile.phone
        except:
            pass
    form = EnquiryForm(initial=initial_data)

    reviews = product.reviews.all()
    review_form = ReviewForm()

    if request.method == 'POST':
        if 'submit_enquiry' in request.POST:
            form = EnquiryForm(request.POST)
            if form.is_valid():
                enquiry = form.save(commit=False)
                enquiry.product = product
                enquiry.save()
                messages.success(request, f'Thank you {enquiry.name}! Your enquiry has been sent successfully.')
                return redirect('product_detail', slug=slug)
        
        elif 'submit_review' in request.POST:
            review_form = ReviewForm(request.POST)
            if review_form.is_valid():
                review = review_form.save(commit=False)
                review.product = product
                review.save()
                messages.success(request, 'Your review has been posted!')
                return redirect('product_detail', slug=slug)

    context = {
        'product': product,
        'related_products': related_products,
        'form': form,
        'reviews': reviews,
        'review_form': review_form,
    }
    return render(request, 'shop/product_detail.html', context)


def category_view(request, slug):
    """Products filtered by category."""
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    all_categories = Category.objects.annotate(product_count=Count('products'))
    context = {
        'category': category,
        'products': products,
        'all_categories': all_categories,
    }
    return render(request, 'shop/category.html', context)


def search_view(request):
    """Search products by name or description."""
    query = request.GET.get('q', '').strip()
    products = Product.objects.none()
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query)
        ).select_related('category')

    context = {
        'query': query,
        'products': products,
        'result_count': products.count(),
    }
    return render(request, 'shop/search_results.html', context)


def about_view(request):
    """About the furniture shop."""
    stats = {
        'total_products': Product.objects.count(),
        'total_categories': Category.objects.count(),
        'years_experience': 15,
        'happy_customers': '10,000+',
    }
    return render(request, 'shop/about.html', {'stats': stats})


def contact_view(request):
    initial_data = {}
    if request.user.is_authenticated:
        user = request.user
        initial_data = {
            'name': f"{user.first_name} {user.last_name}".strip() or user.username,
            'email': user.email,
        }
        try:
            initial_data['phone'] = user.profile.phone
        except:
            pass
    form = EnquiryForm(initial=initial_data)
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save()
            messages.success(request, f'Thank you {enquiry.name}! We received your message and will get back to you within 24 hours.')
            return redirect('contact')
        else:
            messages.error(request, 'Please fill in all required fields correctly.')

    context = {'form': form}
    return render(request, 'shop/contact.html', context)

@login_required
def wishlist_view(request):
    """View user's wishlist."""
    items = Wishlist.objects.filter(user=request.user).select_related('product')
    return render(request, 'shop/wishlist.html', {'items': items})


@login_required
def toggle_wishlist(request, product_id):
    """Add or remove product from wishlist."""
    product = get_object_or_404(Product, id=product_id)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    
    if not created:
        wishlist_item.delete()
        messages.info(request, f'{product.name} removed from wishlist.')
    else:
        messages.success(request, f'{product.name} added to wishlist!')
        
    return redirect(request.META.get('HTTP_REFERER', 'product_list'))
def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f"Account created for {user.first_name}! You can now login with your email.")
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Count, F

@staff_member_required
def admin_report(request):
    """Generate system-wide reports for admin."""
    paid_orders = Order.objects.filter(status__in=['paid', 'success', 'processing', 'shipped', 'delivered'])
    total_revenue = paid_orders.aggregate(total=Sum('total_amount'))['total'] or 0
    total_orders = paid_orders.count()
    
    sales_by_category = {}
    from .models import OrderItem
    for item in OrderItem.objects.filter(order__status__in=['paid', 'success', 'processing', 'shipped', 'delivered']):
        if item.product and item.product.category:
            cat_name = item.product.category.name
            sales_by_category[cat_name] = sales_by_category.get(cat_name, 0) + (item.price * item.quantity)
            
    top_products = OrderItem.objects.filter(order__status__in=['paid', 'success', 'processing', 'shipped', 'delivered']) \
                    .values('product__name') \
                    .annotate(total_sales=Sum('quantity'), total_revenue=Sum(F('price') * F('quantity'))) \
                    .order_by('-total_sales')[:5]

    recent_enquiries = Enquiry.objects.all().order_by('-date_submitted')[:5]
    total_enquiries = Enquiry.objects.all().count()

    context = {
        'total_revenue': total_revenue,
        'total_orders': total_orders,
        'sales_by_category': sales_by_category,
        'top_products': top_products,
        'recent_enquiries': recent_enquiries,
        'total_enquiries': total_enquiries,
        'title': 'Business Performance Report'
    }
    return render(request, 'admin/report.html', context)


@staff_member_required
def enquiry_quick_status(request, enquiry_id, status):
    """Quick status update for enquiry from admin list — Done (replied) or Cancel (read)."""
    valid_statuses = ['replied', 'read', 'new']
    if status in valid_statuses:
        Enquiry.objects.filter(id=enquiry_id).update(status=status)
    return redirect('/admin/shop/enquiry/')


