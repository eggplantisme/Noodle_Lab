from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Noodle Lab"
admin.site.site_title = "Noodle Lab"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("bossadmin/", include("bossadmin.urls")),
    path("reservations/", include("reservations.urls", namespace="reservations")),
    path("shop/", include("shop.urls", namespace="shop")),
    path("", include("core.urls")),
]
