
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-sojex-furniture-mca-project-2024-secret-key-xyz'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'jazzmin',                          # Must be BEFORE django.contrib.admin
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'shop',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'FurnitureProject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'shop.context_processors.nav_categories',
                'shop.context_processors.site_settings',
                'shop.context_processors.admin_stats',
                'shop.context_processors.cart_count',
            ],
        },
    },
]

WSGI_APPLICATION = 'FurnitureProject.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ─── Jazzmin Admin Theme ────────────────────────────────────────────────────
JAZZMIN_SETTINGS = {
    "site_title": "SOJEX Furniture Admin",
    "site_header": "SOJEX Furniture",
    "site_brand": "SOJEX Furniture",
    "welcome_sign": "",
    "copyright": "SOJEX Furniture © 2024",
    # Remove the emblem – show text logo only
    "site_logo": None,
    "login_logo": None,
    "login_logo_dark": None,
    "site_logo_classes": "img-circle",
    "site_icon": None,
    "show_sidebar": True,
    "navigation_expanded": True,
    "icons": {
        "shop.category": "fas fa-tags",
        "shop.product": "fas fa-couch",
        "shop.enquiry": "fas fa-envelope",
        "auth.user": "fas fa-user",
        "auth.group": "fas fa-users",
    },
    "hide_models": ["auth.user", "auth.group", "shop.sitesettings"],
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",
    "related_modal_active": True,
    "custom_css": "css/admin_custom.css",
    "custom_js": None,
    "show_ui_builder": False,
    "changeform_format": "horizontal_tabs",
    "topmenu_links": [
        {"name": "Visit Website", "url": "/", "new_window": True, "icon": "fas fa-globe"},
        {"name": "Products", "url": "admin:shop_product_changelist", "icon": "fas fa-couch"},
        {"name": "Enquiries", "url": "admin:shop_enquiry_changelist", "icon": "fas fa-envelope-open"},
    ],
    "usermenu_links": [
        {"name": "Visit Website", "url": "/", "new_window": True, "icon": "fas fa-globe"},
    ],
    "custom_links": {
        "shop": [
            {
                "name": "Business Report",
                "url": "/admin-report/",
                "icon": "fas fa-chart-bar"
            }
        ]
    },


    "theme": "flatly",

    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-light",
    "accent": "accent-warning",
    "navbar": "navbar-white navbar-light",
    "no_navbar_border": True,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-light-warning",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "flatly",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-outline-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },
}
# ─── Authentication Redirects ──────────────────────────────────────────────
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'

# ─── Razorpay Integration ──────────────────────────────────────────────────
RAZORPAY_KEY_ID = 'rzp_test_RrXjC5OkfPyjgj'
RAZORPAY_KEY_SECRET = 'XhL8RkmE5hLOgK274fPVlEeb'
# ─── Authentication Backends ──────────────────────────────────────────────
AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'shop.backends.EmailBackend',
]
