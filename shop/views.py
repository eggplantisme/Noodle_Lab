from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .cart import add_to_cart, cart_lines, cart_total, clear_cart, set_quantity
from .forms import CheckoutForm
from .models import Order, OrderLine, Product


def product_list(request):
    products = Product.objects.filter(is_active=True)
    return render(request, "shop/list.html", {"products": products})


@require_POST
def add_product(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    try:
        qty = int(request.POST.get("quantity", 1))
    except ValueError:
        qty = 1
    add_to_cart(request, product, qty)
    messages.success(request, f"Added “{product.name}” to your basket.")
    return redirect("shop:list")


def cart_view(request):
    lines = cart_lines(request)
    total = cart_total(lines)
    checkout_form = CheckoutForm()
    return render(
        request,
        "shop/cart.html",
        {"lines": lines, "total": total, "checkout_form": checkout_form},
    )


@require_POST
def update_line(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    try:
        qty = int(request.POST.get("quantity", 0))
    except ValueError:
        qty = 0
    set_quantity(request, product, qty)
    return redirect("shop:cart")


@require_POST
def checkout(request):
    lines = cart_lines(request)
    if not lines:
        messages.warning(request, "Your basket is empty.")
        return redirect("shop:cart")

    form = CheckoutForm(request.POST)
    if not form.is_valid():
        return render(
            request,
            "shop/cart.html",
            {
                "lines": lines,
                "total": cart_total(lines),
                "checkout_form": form,
            },
        )

    data = form.cleaned_data
    total_cents = sum(product.price_cents * qty for product, qty, _ in lines)

    delivery_address = ""
    if data["fulfillment"] == Order.Fulfillment.DELIVERY:
        delivery_address = (data.get("delivery_address") or "").strip()

    order = Order.objects.create(
        email=data["email"].strip(),
        phone=(data.get("phone") or "").strip(),
        fulfillment=data["fulfillment"],
        delivery_address=delivery_address,
        payment_method=data["payment_method"],
        total_cents=total_cents,
    )
    for product, qty, _ in lines:
        OrderLine.objects.create(
            order=order,
            product=product,
            quantity=qty,
            unit_price_cents=product.price_cents,
        )

    clear_cart(request)
    messages.success(
        request,
        "Thanks — your order was received. We will follow up by email.",
    )
    return redirect("shop:order_thanks", pk=order.pk)


def order_thanks(request, pk):
    order = get_object_or_404(
        Order.objects.prefetch_related("lines__product"),
        pk=pk,
    )
    return render(request, "shop/order_thanks.html", {"order": order})
