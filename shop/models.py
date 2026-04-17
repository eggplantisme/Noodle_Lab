import uuid

from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    price_cents = models.PositiveIntegerField(help_text="Price in cents (e.g. 850 = €8.50)")
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name

    @property
    def price_eur(self):
        return self.price_cents / 100


class Order(models.Model):
    class Fulfillment(models.TextChoices):
        PICKUP = "pickup", "Pickup at Noodle Lab"
        DELIVERY = "delivery", "Delivery"

    class PaymentMethod(models.TextChoices):
        CASH = "cash", "Cash"
        CARD = "card", "Card (in person)"
        IDEAL = "ideal", "iDEAL (we send a link)"
        OTHER = "other", "Other — we will contact you"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    fulfillment = models.CharField(max_length=20, choices=Fulfillment.choices)
    delivery_address = models.TextField(blank=True)
    payment_method = models.CharField(max_length=20, choices=PaymentMethod.choices)
    total_cents = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Order {str(self.id)[:8]} · {self.email}"

    @property
    def total_eur(self):
        return self.total_cents / 100


class OrderLine(models.Model):
    order = models.ForeignKey(Order, related_name="lines", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price_cents = models.PositiveIntegerField()

    def __str__(self) -> str:
        return f"{self.quantity}× {self.product.name}"

    @property
    def line_total_eur(self):
        return (self.unit_price_cents * self.quantity) / 100
