from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("name", "tel", "guests", "date", "time", "status", "created_at")
    list_filter = ("status", "date")
    search_fields = ("name", "tel")
    ordering = ("-created_at",)
    date_hierarchy = "date"
