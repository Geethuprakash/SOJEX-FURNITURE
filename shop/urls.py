
from django.urls import path
from . import views

urlpatterns = [
    path('',                        views.home,           name='home'),
    path('products/',               views.product_list,   name='product_list'),
    path('product/<slug:slug>/',    views.product_detail, name='product_detail'),
    path('category/<slug:slug>/',   views.category_view,  name='category'),
    path('search/',                 views.search_view,    name='search'),
    path('about/',                  views.about_view,     name='about'),
    path('contact/',                views.contact_view,   name='contact'),
    path('wishlist/',               views.wishlist_view,  name='wishlist'),
    path('wishlist/toggle/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),
    path('register/',               views.register,       name='register'),
    path('profile/',                views.profile_view,   name='profile'),
    
    # Cart & Checkout
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:item_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('payment/verify/', views.verify_payment, name='verify_payment'),
    
    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
    path('orders/<int:order_id>/pay/', views.initiate_payment, name='make_payment'),
    path('admin-report/', views.admin_report, name='admin_report'),
    path('enquiry-status/<int:enquiry_id>/<str:status>/', views.enquiry_quick_status, name='enquiry_quick_status'),
]


