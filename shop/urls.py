from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.product_list, name="list"),
    path("cart/", views.cart_view, name="cart"),
    path("add/<int:pk>/", views.add_product, name="add"),
    path("line/<int:pk>/", views.update_line, name="update_line"),
    path("checkout/", views.checkout, name="checkout"),
    path("order/<uuid:pk>/thanks/", views.order_thanks, name="order_thanks"),
]
