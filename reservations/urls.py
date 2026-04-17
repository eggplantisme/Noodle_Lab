from django.urls import path

from . import views

app_name = "reservations"

urlpatterns = [
    path("", views.reserve, name="reserve"),
    path("success/<uuid:pk>/", views.reserve_success, name="success"),
    path("status/", views.status_lookup, name="status"),
    path("cancel/<uuid:pk>/", views.cancel_reservation, name="cancel"),
]
