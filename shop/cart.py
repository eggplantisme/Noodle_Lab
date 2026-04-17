from __future__ import annotations

from decimal import Decimal

from .models import Product

CART_SESSION_KEY = "shop_cart"


def get_cart(request) -> dict[str, int]:
    cart = request.session.get(CART_SESSION_KEY)
    if not isinstance(cart, dict):
        cart = {}
        request.session[CART_SESSION_KEY] = cart
    return cart


def add_to_cart(request, product: Product, quantity: int = 1) -> None:
    cart = get_cart(request)
    key = str(product.pk)
    cart[key] = min(99, cart.get(key, 0) + max(0, quantity))
    request.session[CART_SESSION_KEY] = cart
    request.session.modified = True


def set_quantity(request, product: Product, quantity: int) -> None:
    cart = get_cart(request)
    key = str(product.pk)
    if quantity <= 0:
        cart.pop(key, None)
    else:
        cart[key] = min(99, quantity)
    request.session[CART_SESSION_KEY] = cart
    request.session.modified = True


def clear_cart(request) -> None:
    request.session[CART_SESSION_KEY] = {}
    request.session.modified = True


def cart_lines(request) -> list[tuple[Product, int, Decimal]]:
    cart = get_cart(request)
    ids = [int(k) for k in cart if str(k).isdigit()]
    products = {p.pk: p for p in Product.objects.filter(pk__in=ids, is_active=True)}
    lines: list[tuple[Product, int, Decimal]] = []
    for sid, qty in cart.items():
        if not str(sid).isdigit():
            continue
        p = products.get(int(sid))
        if p and qty > 0:
            subtotal = Decimal(p.price_cents * qty) / 100
            lines.append((p, qty, subtotal))
    return lines


def cart_total(lines: list[tuple[Product, int, Decimal]]) -> Decimal:
    return sum((ln[2] for ln in lines), Decimal("0"))
