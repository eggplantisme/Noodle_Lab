from django.http import Http404
from django.shortcuts import render
from django.urls import reverse

# In-store digital menus — edit items here. Use image=None / price=None until ready.
GARNISH_QIN = "coriander, Asian pickles, pak choi"
GARNISH_CHUAN = "coriander, spring onion, minced garlic, Asian pickles, pak choi"

MENU_BOARDS = {
    "featured": {
        "board_title": "Qin & Chuan Noodles",
        "footer_note": "Hand-pulled noodles · Made to order",
        "hint": "Ask staff for mild or spicy",
        "layout": "duo",
        "items": [
            {
                "name": "Qin Noodle \n with Beef",
                "name_zh": "秦面牛肉",
                "price": "16.90",
                "image": "images/menu/Qin_Beef.png",
                "tagline": f"Slow-braised beef, {GARNISH_QIN}",
            },
            {
                "name": "Chuan Noodle \n with Wanza",
                "name_zh": "川面碗杂",
                "price": "16.90",
                "image": "images/menu/Chuan_wanza.png",
                "tagline": f"Chickpea puree, pork and beef mince, chili oil, {GARNISH_CHUAN}",
                "tip": {
                    "kicker": ["Chef's", "Tip!"],
                    "lines": ["Extra", "Tomato sauce", "€0.50"],
                },
                "heat": [
                    "No Spice",
                    "🌶️ Mild",
                    "🌶️🌶️ Medium",
                    "🌶️🌶️🌶️ Hot",
                ],
            },
        ],
    },
    "mains": {
        "board_title": "More Toppings",
        "footer_note": "Hand-pulled noodles · Made to order",
        "hint": "Ask staff for mild or spicy",
        "layout": "trio",
        "items": [
            {
                "name": "Qin Noodle \n with Pork",
                "name_zh": "秦面猪肉",
                "price": "16.90",
                "image": "images/menu/Qin_Pork.png",
                "tagline": f"Tomato, slow-braised pork, {GARNISH_QIN}",
            },
            {
                "name": "Chuan Noodle \n with Tofu",
                "name_zh": "川面豆腐香菇",
                "price": "15.90",
                "image": "images/menu/Chuan_Tofu.png",
                "tagline": f"Chili oil, tofu, shiitake mushrooms, {GARNISH_CHUAN}",
                "vegan": True,
            },
            {
                "name": "Chuan Noodle \n with Eggplant",
                "name_zh": "川面茄子",
                "price": "15.90",
                "image": "images/menu/Chuan_Eggplant.png",
                "tagline": f"Chili oil, fried eggplant, {GARNISH_CHUAN}",
                "vegan": True,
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
                "vegan": True,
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
                "vegan": True,
            },
            {
                "name": "Dumplings",
                "name_zh": "饺子",
                "prices": [
                    {"label": "5pc", "value": "5.80"},
                ],
                "image": "images/menu/Sides_Dumpling.png",
                "tagline": "fried dumplings with",
                "variants": [
                    {"name": "Chicken"},
                    {"name": "Veggie", "vegan": True},
                ],
            },
            {
                "name": "Spring Rolls",
                "name_zh": "春卷",
                "prices": [
                    {"label": "6pc", "value": "4.90"},
                ],
                "image": "images/menu/Sides_chunjuan.png",
                "tagline": "spring roll wrappers with vegetable filling",
                "vegan": True,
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
                "vegan": True,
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

MENU_CYCLE = ("featured", "mains", "sides")
MENU_ALIASES = {"noodles": "featured", "qin": "mains", "chuan": "mains"}


def home(request):
    return render(request, "core/home.html")


def _menu_rotate(request):
    rotate = request.GET.get("rotate", "ccw")
    if rotate not in {"cw", "ccw", "0", "off", "none"}:
        rotate = "ccw"
    if rotate in {"0", "off", "none"}:
        return ""
    return rotate


SCREEN_VIDEOS = (
    "video/screen-1.mp4",
    "video/screen-2.mp4",
)


def video_board(request):
    """Fullscreen in-store video loop for a portrait-mounted display."""
    rotate = _menu_rotate(request)
    return render(
        request,
        "core/video_board.html",
        {
            "videos": SCREEN_VIDEOS,
            "rotate": rotate,
        },
    )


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
            "rotate": rotate,
            "page_index": page_index,
            "page_count": len(MENU_CYCLE),
            "cycle": cycle,
            "next_url": next_url,
        },
    )
