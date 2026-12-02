
from pathlib import Path
import os

# ==========================================
# BASE DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent


# ==========================================
# SECURITY SETTINGS
# ==========================================

SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-z2j0oo+d-h*w*f)x4=j!9jmv#)kpfemoixh3p*q0p2^%9^vvs9'
)

DEBUG = False

ALLOWED_HOSTS = ["*"]


# ==========================================
# APPLICATION DEFINITION
# ==========================================

INSTALLED_APPS = [
    # Django Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',

    # Django Allauth
    'allauth',
    'allauth.account',
    'allauth.socialaccount',

    # Social Login Providers
    'allauth.socialaccount.providers.google',
    'allauth.socialaccount.providers.openid_connect',

    # Custom App
    'jobportal',

    # Crispy Forms
    'crispy_forms',
    'crispy_bootstrap5',
]


# ==========================================
# MIDDLEWARE
# ==========================================

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',

    # Allauth Middleware
    'allauth.account.middleware.AccountMiddleware',
]


# ==========================================
# URL CONFIGURATION
# ==========================================

ROOT_URLCONF = 'Ramin_1508_JobPortal.urls'


# ==========================================
# TEMPLATE CONFIGURATION
# ==========================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        'DIRS': [],

        'APP_DIRS': True,

        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'Ramin_1508_JobPortal.wsgi.application'


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ==========================================
# PASSWORD VALIDATION
# ==========================================

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ==========================================
# INTERNATIONALIZATION
# ==========================================

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Asia/Dhaka'

USE_I18N = True

USE_TZ = True


# ==========================================
# STATIC FILES CONFIGURATION
# ==========================================

STATIC_URL = '/static/'

STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'





# ==========================================
# MEDIA FILES CONFIGURATION
# ==========================================

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR / 'media'


# ==========================================
# CUSTOM USER MODEL
# ==========================================

AUTH_USER_MODEL = 'jobportal.User'

LOGIN_URL = 'login_view'

LOGIN_REDIRECT_URL = 'home_view'

LOGOUT_REDIRECT_URL = 'home_view'


# ==========================================
# AUTHENTICATION BACKENDS
# ==========================================

AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]


# ==========================================
# DJANGO SITES
# ==========================================

SITE_ID = 1


# ==========================================
# DJANGO ALLAUTH ACCOUNT SETTINGS
# ==========================================

ACCOUNT_LOGIN_METHODS = {'username', 'email'}

ACCOUNT_SIGNUP_FIELDS = [
    'username*',
    'email*',
]

ACCOUNT_EMAIL_VERIFICATION = 'optional'

ACCOUNT_UNIQUE_EMAIL = True


# ==========================================
# SOCIAL ACCOUNT SETTINGS
# ==========================================

SOCIALACCOUNT_AUTO_SIGNUP = True

SOCIALACCOUNT_EMAIL_REQUIRED = True

SOCIALACCOUNT_QUERY_EMAIL = True

SOCIALACCOUNT_EMAIL_AUTHENTICATION = False

SOCIALACCOUNT_LOGIN_ON_GET = False


# ==========================================
# SOCIAL LOGIN PROVIDERS
# ==========================================

SOCIALACCOUNT_PROVIDERS = {

    # GOOGLE LOGIN
    'google': {
        'SCOPE': [
            'profile',
            'email',
        ],
        'AUTH_PARAMS': {
            'access_type': 'online',
        },
    },

    # LINKEDIN LOGIN
    'openid_connect': {
        'APPS': [
            {
                'provider_id': 'linkedin',
                'name': 'LinkedIn',

                'client_id': os.environ.get(
                    'LINKEDIN_CLIENT_ID',
                    'YOUR_LINKEDIN_CLIENT_ID'
                ),

                'secret': os.environ.get(
                    'LINKEDIN_CLIENT_SECRET',
                    'YOUR_LINKEDIN_CLIENT_SECRET'
                ),

                'settings': {
                    'server_url': 'https://www.linkedin.com/oauth',
                },
            },
        ],
    },
}


# ==========================================
# CRISPY FORMS CONFIGURATION
# ==========================================

CRISPY_ALLOWED_TEMPLATE_PACKS = 'bootstrap5'

CRISPY_TEMPLATE_PACK = 'bootstrap5'


# ==========================================
# DEFAULT PRIMARY KEY
# ==========================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
