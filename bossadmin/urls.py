from django.urls import path

from . import views

app_name = "bossadmin"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("login/submit/", views.login_submit, name="login_submit"),
    path("logout/", views.logout_view, name="logout"),
    path("reservations/", views.reservations_list, name="reservations"),
    path("reservations/feed/", views.reservations_feed, name="reservations_feed"),
    path(
        "reservations/<uuid:pk>/confirm/",
        views.reservation_confirm,
        name="reservation_confirm",
    ),
    path(
        "reservations/<uuid:pk>/decline/",
        views.reservation_decline,
        name="reservation_decline",
    ),
    path("orders/", views.orders_list, name="orders"),
    path("orders/<uuid:pk>/", views.order_detail, name="order_detail"),
]
