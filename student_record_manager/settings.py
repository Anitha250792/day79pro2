import os

from pathlib import Path
 
# Optional: use python-decouple (only if installed)

# from decouple import config
 
BASE_DIR = Path(__file__).resolve().parent.parent
 
# SECURITY WARNING: keep the secret key secret in production

SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')

# SECRET_KEY = config('SECRET_KEY')  # Uncomment if using decouple
 
DEBUG = os.environ.get('DEBUG', '') != 'False'

# DEBUG = config('DEBUG', default=False, cast=bool)
 
ALLOWED_HOSTS = ['*']  # Or set to your Render domain
 
# Application definition

INSTALLED_APPS = [

    'django.contrib.admin',

    'django.contrib.auth',

    'django.contrib.contenttypes',

    'django.contrib.sessions',

    'django.contrib.messages',

    'django.contrib.staticfiles',

    'students',

]
 
MIDDLEWARE = [

    'django.middleware.security.SecurityMiddleware',

    'whitenoise.middleware.WhiteNoiseMiddleware',  # ✅ Whitenoise middleware

    'django.contrib.sessions.middleware.SessionMiddleware',

    'django.middleware.common.CommonMiddleware',

    'django.middleware.csrf.CsrfViewMiddleware',

    'django.contrib.auth.middleware.AuthenticationMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',

    'django.middleware.clickjacking.XFrameOptionsMiddleware',

]
 
ROOT_URLCONF = 'student_record_manager.urls'
 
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

            ],

        },

    },

]
 
WSGI_APPLICATION = 'student_record_manager.wsgi.application'
 
# Database (SQLite for now)

DATABASES = {

    'default': {

        'ENGINE': 'django.db.backends.sqlite3',

        'NAME': BASE_DIR / 'db.sqlite3',

    }

}
 
# Password validation

AUTH_PASSWORD_VALIDATORS = [

    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},

    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},

]
 
# 🌍 Timezone & language

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Asia/Kolkata'  # ✅ Your requested timezone

USE_I18N = True

USE_L10N = True

USE_TZ = True
 
# 🧾 Static Files (Render + Whitenoise)

STATIC_URL = '/static/'

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

STATICFILES_DIRS = [BASE_DIR / 'students' / 'static']
 
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'  # ✅ Whitenoise
 
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

 