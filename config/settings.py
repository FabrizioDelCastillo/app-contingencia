"""
Django settings for config project.
Configurado para desarrollo local y producción en Railway.
"""

from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# ==============================================================
# SEGURIDAD
# ==============================================================

# En Railway debes agregar SECRET_KEY como variable de entorno
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-2*nmgstvv#j)942+rl#fdh43_bxe)v0tb4c^0-o!cu(%$^cq!8')

# En Railway se pone en False automáticamente via variable de entorno
DEBUG = os.environ.get('DEBUG', 'True') == 'True'

# Permite tu dominio de Railway y localhost
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')


# ==============================================================
# APLICACIONES
# ==============================================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'registros',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',        # <-- Para archivos estáticos en Railway
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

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

WSGI_APPLICATION = 'config.wsgi.application'


# ==============================================================
# BASE DE DATOS
# En local usa SQLite, en Railway usa PostgreSQL automáticamente
# ==============================================================

DATABASE_URL = os.environ.get('DATABASE_URL')

if DATABASE_URL:
    # Railway: usa PostgreSQL
    import dj_database_url
    DATABASES = {
        'default': dj_database_url.parse(DATABASE_URL)
    }
else:
    # Local: sigue usando SQLite normal
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }


# ==============================================================
# VALIDACIÓN DE CONTRASEÑAS
# ==============================================================

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ==============================================================
# IDIOMA Y ZONA HORARIA - LIMA, PERÚ
# ==============================================================

LANGUAGE_CODE = 'es-pe'

TIME_ZONE = 'America/Lima'

USE_I18N = True

USE_TZ = True


# ==============================================================
# ARCHIVOS ESTÁTICOS (CSS, JS)
# ==============================================================

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# WhiteNoise para servir estáticos en Railway
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'


# ==============================================================
# ARCHIVOS MEDIA (imágenes subidas por usuarios)
# En local se guardan en /media/
# En Railway se usa Cloudinary (configura las variables de entorno)
# ==============================================================

CLOUDINARY_URL = os.environ.get('CLOUDINARY_URL')

if CLOUDINARY_URL:
    # Railway: usa Cloudinary para imágenes
    import cloudinary
    import cloudinary.uploader
    import cloudinary.api

    cloudinary.config(
        cloudinary_url=CLOUDINARY_URL
    )

    DEFAULT_FILE_STORAGE = 'cloudinary_storage.storage.MediaCloudinaryStorage'
    MEDIA_URL = '/media/'
else:
    # Local: guarda imágenes en carpeta /media/
    MEDIA_URL = '/media/'
    MEDIA_ROOT = BASE_DIR / 'media'


# ==============================================================
# LOGIN / LOGOUT
# ==============================================================

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'login'


# ==============================================================
# CLAVE PRIMARIA POR DEFECTO
# ==============================================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'