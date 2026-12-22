from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("museapp.urls")),
    path('artifactmanager/', include('artifactmanager.urls')),
]