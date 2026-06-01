from django.db import migrations


def seed(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    rows = [
        ("Shoyu clarity kit", "shoyu-clarity-kit", "Soy–chicken blend, noodles for two, aroma oil.", 1895, 1),
        ("Miso experiment set", "miso-experiment-set", "White miso base, corn butter option, spring onion pack.", 1995, 2),
        ("QinChuan chili crunch", "qinchuan-chili-crunch", "Small batch, warm heat, toasted garlic notes.", 895, 3),
        ("Soft egg pack (4)", "soft-egg-pack", "Soy-marinated eggs — ready to halve and serve.", 650, 4),
    ]
    for name, slug, desc, cents, order in rows:
        Product.objects.get_or_create(
            slug=slug,
            defaults={
                "name": name,
                "description": desc,
                "price_cents": cents,
                "is_active": True,
                "sort_order": order,
            },
        )


def unseed(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    Product.objects.filter(
        slug__in=[
            "shoyu-clarity-kit",
            "miso-experiment-set",
            "qinchuan-chili-crunch",
            "soft-egg-pack",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("shop", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
