from django.http import Http404
from django.shortcuts import render
from django.urls import reverse

# In-store digital menus — edit items here. Use image=None / price=None until ready.
SHARED_QIN = {
    "label": "Every Qin bowl",
    "label_zh": "秦面标配",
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
                {"en": "Zha cai", "zh": "榨菜"},
                {"en": "Pak Choi", "zh": "油菜"},
            ],
        },
    ],
}

SHARED_CHUAN = {
    "label": "Every Chuan bowl",
    "label_zh": "川面标配",
    "groups": [
        {
            "name": "Sauce",
            "name_zh": "酱汁",
            "items": [
                {"en": "Doubanjiang", "zh": "豆瓣酱"},
                {"en": "Base", "zh": "底味汁"},
                {"en": "Chili oil", "zh": "辣椒油"},
            ],
        },
        {
            "name": "Garnish",
            "name_zh": "配菜",
            "items": [
                {"en": "Coriander", "zh": "香菜"},
                {"en": "Spring onion", "zh": "葱花"},
                {"en": "Minced garlic", "zh": "蒜末"},
                {"en": "Zha cai", "zh": "榨菜"},
                {"en": "Pak Choi", "zh": "油菜"},
                
            ],
        },
    ],
}

MENU_BOARDS = {
    "featured": {
        "board_title": "Qin & Chuan · Beef",
        "footer_note": "Hand-pulled noodles · Made to order",
        "hint": "Ask staff for mild or spicy",
        "layout": "duo",
        "items": [
            {
                "name": "Qin Noodle \n with Beef",
                "name_zh": "秦面牛肉",
                "price": "16.90",
                "image": "images/menu/Qin_Beef.png",
                "tagline": "Tomato, slow-braised beef, hand-pulled noodles",
                "shared": SHARED_QIN,
            },
            {
                "name": "Chuan Noodle with Beef",
                "name_zh": "川面牛肉",
                "price": "16.90",
                "image": "images/menu/Chuan_Beef.png",
                "tagline": "Chili oil, slow-braised beef, hand-pulled noodles",
                "shared": SHARED_CHUAN,
            },
        ],
    },
    "qin": {
        "board_title": "Qin Noodles",
        "footer_note": "Qin noodles · Tomato and slow toppings",
        "hint": "Ask staff for mild or spicy",
        "layout": "grid-2",
        "shared": SHARED_QIN,
        "items": [
            {
                "name": "Pork",
                "name_zh": "猪肉",
                "price": "16.90",
                "image": "images/menu/Qin_Pork.png",
                "tagline": "slow-braised pork",
            },
            {
                "name": "Tofu & shiitake",
                "name_zh": "豆腐香菇",
                "price": "15.90",
                "image": "images/menu/Qin_Tofu.png",
                "tagline": "tofu, shiitake mushrooms",
            },
            {
                "name": "Eggplant",
                "name_zh": "茄子",
                "price": "15.90",
                "image": "images/menu/Qin_Eggplant.png",
                "tagline": "fried eggplant",
            },
            {
                "name": "Wanza",
                "name_zh": "碗杂",
                "price": "16.90",
                "image": "images/menu/Qin_wanza.png",
                "tagline": "chickpea puree, pork and beef mince, house bean sauce",
            },
        ],
    },
    "chuan": {
        "board_title": "Chuan Noodles",
        "footer_note": "Chuan noodles · Chili oil and heat",
        "hint": "Ask staff for mild or spicy",
        "layout": "grid-2",
        "shared": SHARED_CHUAN,
        "items": [
            {
                "name": "Pork",
                "name_zh": "猪肉",
                "price": "16.90",
                "image": "images/menu/Chuan_Pork.png",
                "tagline": "slow-braised pork",
            },
            {
                "name": "Tofu & shiitake",
                "name_zh": "豆腐香菇",
                "price": "15.90",
                "image": "images/menu/Chuan_Tofu.png",
                "tagline": "tofu, shiitake mushrooms",
            },
            {
                "name": "Eggplant",
                "name_zh": "茄子",
                "price": "15.90",
                "image": "images/menu/Chuan_Eggplant.png",
                "tagline": "fried eggplant",
            },
            {
                "name": "Wanza",
                "name_zh": "碗杂",
                "price": "16.90",
                "image": "images/menu/Chuan_wanza.png",
                "tagline": "chickpea puree, pork and beef mince, house bean sauce",
            },
        ],
    },
    "sides": {
        "board_title": "Sides & snacks",
        "footer_note": "Sides & snacks · Made to order",
        "hint": "Ask staff for today's batches",
        "layout": "grid-3",
        "items": [
            {
                "name": "Cucumber",
                "name_zh": "黄瓜",
                "price": "4.90",
                "image": "images/menu/Sides_Cucumber.png",
                "tagline": "fresh cucumber slices with sesame sauce",
            },
            {
                "name": "Gua Bao",
                "name_zh": "刈包",
                "price": "6.80",
                "image": "images/menu/Sides_Bao.png",
                "tagline": "steamed bao bun with crispy chicken, lettuce, pickled cucumber, and your choice of classic, mango, or spicy mayo",
            },
            {
                "name": "Kimchi",
                "name_zh": "泡菜",
                "price": "4.50",
                "image": "images/menu/Sides_Kimuchi.png",
                "tagline": "fermented Chinese cabbage, sour and spicy",
            },
            {
                "name": "Dumplings",
                "name_zh": "饺子",
                "prices": [
                    {"label": "5pc", "value": "5.80"},
                ],
                "image": "images/menu/Sides_Dumpling.png",
                "tagline": "fried dumplings with chicken and soy protein filling",
            },
            {
                "name": "Spring Rolls",
                "name_zh": "春卷",
                "prices": [
                    {"label": "6pc", "value": "4.90"},
                ],
                "image": "images/menu/Sides_chunjuan.png",
                "tagline": "spring roll wrappers with vegetable filling",
            },
            {
                "name": "Xiaolongbao",
                "name_zh": "小笼包",
                "prices": [
                    {"label": "4pc", "value": "5.80"},
                ],
                "image": "images/menu/Sides_xiaolongbao.png",
                "tagline": "steamed pork soup dumplings with spring onion and ginger",
            },
            {
                "name": "Custard Bun",
                "name_zh": "奶黄包",
                "prices": [
                    {"label": "2pc", "value": "5.80"},
                ],
                "image": "images/menu/Sides_naihuang.png",
                "tagline": "steamed bun dough, custard filling",
            },
            {
                "name": "Siu Mai",
                "name_zh": "烧卖",
                "prices": [
                    {"label": "4pc", "value": "5.80"},
                ],
                "image": "images/menu/Sides_siumai.png",
                "tagline": "pork and prawn siu mai with shiitake and water chestnut",
            },
            {
                "name": "Fried Chicken",
                "name_zh": "炸鸡",
                "price": "6.80",
                "image": "images/menu/Sides_Chicken.png",
                "tagline": "chicken, crispy coating, house seasoning",
            },
        ],
    },
}

MENU_CYCLE = ("featured", "qin", "chuan", "sides")
MENU_ALIASES = {"noodles": "featured"}


def home(request):
    return render(request, "core/home.html")


def _menu_rotate(request):
    rotate = request.GET.get("rotate", "ccw")
    if rotate not in {"cw", "ccw", "0", "off", "none"}:
        rotate = "ccw"
    if rotate in {"0", "off", "none"}:
        return ""
    return rotate


def menu_board(request, kind="featured"):
    """Fullscreen in-store menu for a portrait-mounted display."""
    kind = MENU_ALIASES.get(kind, kind)
    board = MENU_BOARDS.get(kind)
    if board is None:
        raise Http404("Unknown menu board")

    page_index = MENU_CYCLE.index(kind) + 1 if kind in MENU_CYCLE else 1
    next_kind = MENU_CYCLE[page_index % len(MENU_CYCLE)] if kind in MENU_CYCLE else "featured"
    cycle = request.GET.get("cycle") in {"1", "true", "yes", "on"}
    rotate = _menu_rotate(request)

    next_url = reverse(f"menu_board_{next_kind}")
    query = []
    if cycle:
        query.append("cycle=1")
    if rotate:
        query.append(f"rotate={rotate}")
    if query:
        next_url = f"{next_url}?{'&'.join(query)}"

    return render(
        request,
        "core/menu_board.html",
        {
            "kind": kind,
            "layout": board.get("layout", "grid-2"),
            "items": board["items"],
            "board_title": board["board_title"],
            "footer_note": board["footer_note"],
            "hint": board["hint"],
            "shared_blocks": board.get("shareds") or ([board["shared"]] if board.get("shared") else []),
            "rotate": rotate,
            "page_index": page_index,
            "page_count": len(MENU_CYCLE),
            "cycle": cycle,
            "next_url": next_url,
        },
    )
