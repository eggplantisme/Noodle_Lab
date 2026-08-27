from django.shortcuts import render

# In-store digital menu — edit items here. Use image=None until a photo is ready.
MENU_ITEMS = [
    {
        "name": "Beef Noodle",
        "price": "15",
        "image": "images/menu/beef_menu.png",
        "tagline": "Slow-braised beef on hand-pulled noodles",
        "includes": ["Beef", "Green onion", "Chili oil", "Bok choy"],
    },
    {
        "name": "Tofu Noodle",
        "price": "12",
        "image": None,
        "tagline": "Soft tofu with savory house sauce",
        "includes": ["Tofu", "Green onion", "Chili oil", "Bok choy"],
    },
    {
        "name": "Shiitake Noodle",
        "price": "13",
        "image": None,
        "tagline": "Fragrant mushrooms, rich and earthy",
        "includes": ["Shiitake", "Green onion", "Chili oil", "Bok choy"],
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
            "items": MENU_ITEMS,
            "rotate": rotate,
            "footer_note": "Hand-pulled noodles · Made to order",
        },
    )
