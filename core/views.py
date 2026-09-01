from django.http import Http404
from django.shortcuts import render

# In-store digital menus — edit items here. Use image=None / price=None until ready.
MENU_BOARDS = {
    "noodles": {
        "board_title": "Noodles",
        "footer_note": "Hand-pulled noodles · Made to order",
        "hint": "Ask staff for mild or spicy",
        "shared": {
            "label": "Every bowl",
            "label_zh": "每碗标配",
            "groups": [
                {
                    "name": "Sauce",
                    "name_zh": "酱汁",
                    "items": [
                        {"en": "Tomato", "zh": "番茄酱"},
                        {"en": "Doubanjiang", "zh": "豆瓣酱"},
                        {"en": "Base", "zh": "底味汁"},
                    ],
                },
                {
                    "name": "Garnish",
                    "name_zh": "配菜",
                    "items": [
                        {"en": "Coriander", "zh": "香菜"},
                        {"en": "Spring onion", "zh": "葱花"},
                        {"en": "Zha cai", "zh": "榨菜"},
                    ],
                },
            ],
        },
        "items": [
            {
                "name": "Beef Noodle",
                "name_zh": "牛肉",
                "price": "16.9",
                "image": "images/menu/beef_noodles.png",
                "tagline": "Slow-braised beef on hand-pulled noodles",
            },
            {
                "name": "Tofu & Shiitake Noodle",
                "name_zh": "豆腐香菇",
                "price": "15.9",
                "image": "images/menu/tofu_noodles.png",
                "tagline": "Soft tofu and fragrant mushrooms",
            },
            {
                "name": "Eggplant Noodle",
                "name_zh": "茄子",
                "price": "15.9",
                "image": "images/menu/eggplant_noodles.png",
                "tagline": "Braised eggplant on hand-pulled noodles",
            },
            {
                "name": "House Mix",
                "name_zh": "碗杂",
                "price": None,
                "image": None,
                "tagline": "House mixed toppings on hand-pulled noodles",
            },
        ],
    },
    "sides": {
        "board_title": "Side dishes",
        "footer_note": "Sides & snacks · Made to order",
        "hint": "Ask staff for today's batches",
        "items": [
            {
                "name": "Cucumber",
                "name_zh": "黄瓜",
                "price": "4.9",
                "image": None,
                "tagline": "Cold smashed cucumber",
            },
            {
                "name": "Gua Bao",
                "name_zh": "刈包",
                "price": "6.9",
                "image": None,
                "tagline": "Steamed bun, house filling",
            },
            {
                "name": "Pickles",
                "name_zh": "泡菜",
                "price": "4.5",
                "image": None,
                "tagline": "House pickled vegetables",
            },
            {
                "name": "Dumplings",
                "name_zh": "饺子",
                "prices": [
                    {"label": "5pc", "value": "5.8"},
                    {"label": "10pc", "value": "10.8"},
                ],
                "image": None,
                "tagline": "Steamed dumplings",
            },
            {
                "name": "Spring Rolls",
                "name_zh": "春卷",
                "price": None,
                "image": None,
                "tagline": "",
            },
            {
                "name": "Xiaolongbao",
                "name_zh": "小笼包",
                "price": None,
                "image": None,
                "tagline": "",
            },
            {
                "name": "Custard Bun",
                "name_zh": "奶黄包",
                "price": None,
                "image": None,
                "tagline": "",
            },
            {
                "name": "Siu Mai",
                "name_zh": "烧卖",
                "price": None,
                "image": None,
                "tagline": "",
            },
            {
                "name": "Fried Chicken",
                "name_zh": "炸鸡",
                "prices": [
                    {"label": "5pc", "value": "6.8"},
                    {"label": "10pc", "value": "12.8"},
                ],
                "image": None,
                "tagline": "Crispy fried chicken",
            },
        ],
    },
}


def home(request):
    return render(request, "core/home.html")


def _menu_rotate(request):
    rotate = request.GET.get("rotate", "ccw")
    if rotate not in {"cw", "ccw", "0", "off", "none"}:
        rotate = "ccw"
    if rotate in {"0", "off", "none"}:
        return ""
    return rotate


def menu_board(request, kind="noodles"):
    """Fullscreen in-store menu for a portrait-mounted display."""
    board = MENU_BOARDS.get(kind)
    if board is None:
        raise Http404("Unknown menu board")

    return render(
        request,
        "core/menu_board.html",
        {
            "kind": kind,
            "items": board["items"],
            "board_title": board["board_title"],
            "footer_note": board["footer_note"],
            "hint": board["hint"],
            "shared": board.get("shared"),
            "rotate": _menu_rotate(request),
        },
    )
