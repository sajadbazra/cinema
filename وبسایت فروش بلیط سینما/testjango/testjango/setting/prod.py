from testjango.settings import *
# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/4.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
from django.conf.global_settings import CSRF_COOKIE_SECURE, STATICFILES_DIRS

SECRET_KEY = 'django-insecure-$m4fseqifc2d$l!e1evu4te6c!cq!)-+=##u3n06-*_#ecc6kb'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

#INSTALLED_APPS = []

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
STATIC_URL = 'static/'
#STATIC_ROOT = os.path.join(BASE_DIR,"static")

MEDIA_URL = '/media/'
STATICFILES_DIRS = [
    BASE_DIR / "tikting/static",
    BASE_DIR / "accounts/static",
]

#CSRF_COOKIE_SECURE = True