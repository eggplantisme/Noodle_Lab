from django.contrib import admin

from .models import Order, OrderLine, Product


class OrderLineInline(admin.TabularInline):
    model = OrderLine
    extra = 0
    readonly_fields = ("product", "quantity", "unit_price_cents")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "fulfillment", "payment_method", "total_cents", "created_at")
    list_filter = ("fulfillment", "payment_method", "created_at")
    search_fields = ("email", "phone", "delivery_address")
    readonly_fields = ("id", "created_at", "total_cents")
    inlines = [OrderLineInline]
    date_hierarchy = "created_at"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "price_cents", "is_active", "sort_order")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("sort_order", "name")
