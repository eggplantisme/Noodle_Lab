from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("menu/", views.menu_board, {"kind": "noodles"}, name="menu_board"),
    path("menu/noodles/", views.menu_board, {"kind": "noodles"}, name="menu_board_noodles"),
    path("menu/sides/", views.menu_board, {"kind": "sides"}, name="menu_board_sides"),
]
