from django.shortcuts import render

# Placeholder prices / copy — easy to edit until the real menu is finalized.
MENU_TOPPINGS = [
    {
        "name": "Beef topping",
        "note": "Slow-braised",
        "variants": [
            {"label": "Mild", "spicy": False, "price": "12.50"},
            {"label": "Spicy", "spicy": True, "price": "12.50"},
        ],
    },
    {
        "name": "Tofu topping",
        "note": "Soft tofu",
        "variants": [
            {"label": "Mild", "spicy": False, "price": "10.50"},
            {"label": "Spicy", "spicy": True, "price": "10.50"},
        ],
    },
    {
        "name": "Shiitake topping",
        "note": "Fragrant mushrooms",
        "variants": [
            {"label": "Mild", "spicy": False, "price": "11.00"},
            {"label": "Spicy", "spicy": True, "price": "11.00"},
        ],
    },
]


def home(request):
    return render(request, "core/home.html")


def menu_board(request):
    """Fullscreen in-store menu for a portrait-mounted display."""
    rotate = request.GET.get("rotate", "ccw")
    if rotate not in {"cw", "ccw", "0", "off", "none"}:
        rotate = "ccw"
    if rotate in {"0", "off", "none"}:
        rotate = ""

    return render(
        request,
        "core/menu_board.html",
        {
            "toppings": MENU_TOPPINGS,
            "rotate": rotate,
            "footer_note": "Noodles pulled to order",
        },
    )
