from .base import *

DEBUG=True

ALLOWED_HOSTS = [
    "127.0.0.1",
    "localhost",
]

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

INSTALLED_APPS += [
    "corsheaders",
]

MIDDLEWARE.insert( 
    0, "corsheaders.middleware.CorsMiddleware" 
)

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]