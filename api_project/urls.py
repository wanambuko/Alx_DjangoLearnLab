from django.contrib import admin
from django.urls import path, include  # include allows linking app URLs

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('api.urls')),  # routes the root URL to your api app
]
