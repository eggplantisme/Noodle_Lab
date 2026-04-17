from .cart import get_cart


def cart_summary(request):
    cart = get_cart(request)
    count = sum(cart.values()) if isinstance(cart, dict) else 0
    return {"cart_item_count": count}
