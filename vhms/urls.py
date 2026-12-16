"""
URL configuration for vhms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('admin_user/', include('adminapp.urls')),
    path('doctor/', include('doctor.urls')),
    path('pet_owner/', include('pet_owner.urls')),
]

# Static files are served by WhiteNoise (see settings.MIDDLEWARE).
# Uploaded pet photos live in MEDIA_ROOT and must be served in every environment,
# including DEBUG=False on Render.
urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]
