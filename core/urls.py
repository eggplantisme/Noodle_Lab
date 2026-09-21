from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("menu/", views.menu_board, {"kind": "featured"}, name="menu_board"),
    path("menu/featured/", views.menu_board, {"kind": "featured"}, name="menu_board_featured"),
    path("menu/mains/", views.menu_board, {"kind": "mains"}, name="menu_board_mains"),
    path("menu/qin/", views.menu_board, {"kind": "qin"}, name="menu_board_qin"),
    path("menu/chuan/", views.menu_board, {"kind": "chuan"}, name="menu_board_chuan"),
    path("menu/noodles/", views.menu_board, {"kind": "featured"}, name="menu_board_noodles"),
    path("menu/sides/", views.menu_board, {"kind": "sides"}, name="menu_board_sides"),
    path("screen/", views.video_board, name="video_board"),
    path("screen/order/", views.how_board, name="how_board"),
]
