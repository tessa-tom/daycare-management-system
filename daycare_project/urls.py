from django.contrib import admin
from django.urls import path, include
from daycare import views
urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("accounts/", include("accounts.urls")),
    path("daycare/", include("daycare.urls")),
]
