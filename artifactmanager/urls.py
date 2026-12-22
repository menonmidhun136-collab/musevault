from django.urls import path
from . import views

urlpatterns = [
    path("artifactmanager/", views.artifactmanager_view, name="artifactmanager"),
]