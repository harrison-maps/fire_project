from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('fireandsmokedetection.urls')),
    path('admin/', admin.site.urls),
]
