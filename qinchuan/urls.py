from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "QinChuan"
admin.site.site_title = "QinChuan"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("bossadmin/", include("bossadmin.urls")),
    # Temporarily disabled: reservations
    # path("reservations/", include("reservations.urls", namespace="reservations")),
    # Temporarily disabled: shop / basket
    # path("shop/", include("shop.urls", namespace="shop")),
    path("", include("core.urls")),
]
