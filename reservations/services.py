from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from django.db.models import Sum
from django.utils import timezone

from .constants import MAX_SEATS_PER_SLOT, TIME_SLOTS
from .models import Reservation

TZ = ZoneInfo("Europe/Amsterdam")


def slot_display(t) -> str:
    return t.strftime("%H:%M")


def expire_pending_reservations() -> int:
    """
    Pending requests expire 15 minutes after their slot start (local time),
    matching ippin-ramen-reservations behavior for non-confirmed bookings.
    """
    now = timezone.now().astimezone(TZ)
    updated = 0
    for res in Reservation.objects.filter(status=Reservation.Status.PENDING):
        start = datetime.combine(res.date, res.time, tzinfo=TZ)
        cutoff = start + timedelta(minutes=15)
        if now > cutoff:
            res.status = Reservation.Status.EXPIRED
            res.save(update_fields=["status"])
            updated += 1
    return updated


def occupancy_for_date(d: date) -> dict[str, int]:
    """Guests per HH:MM slot for active (non-cancelled, non-expired) reservations."""
    rows = (
        Reservation.objects.filter(
            date=d,
        )
        .exclude(status__in=[Reservation.Status.CANCELLED, Reservation.Status.EXPIRED])
        .values("time")
        .annotate(total=Sum("guests"))
    )
    out: dict[str, int] = {}
    for row in rows:
        key = slot_display(row["time"])
        out[key] = row["total"] or 0
    return out


def remaining_seats_for_slot(d: date, slot_time, occupancy: dict[str, int] | None = None) -> int:
    key = slot_display(slot_time)
    occ = occupancy if occupancy is not None else occupancy_for_date(d)
    used = occ.get(key, 0)
    return max(0, MAX_SEATS_PER_SLOT - used)


def is_slot_passed(d: date, slot_time, *, now: datetime | None = None) -> bool:
    now = now or timezone.now().astimezone(TZ)
    slot_dt = datetime.combine(d, slot_time, tzinfo=TZ)
    return now > slot_dt


def time_slots_context(selected_time, form_date: date, now: datetime | None = None):
    now = now or timezone.now().astimezone(TZ)
    expire_pending_reservations()
    occ = occupancy_for_date(form_date)
    slots = []
    for t in TIME_SLOTS:
        key = slot_display(t)
        rem = remaining_seats_for_slot(form_date, t, occ)
        passed = is_slot_passed(form_date, t, now=now)
        full = rem <= 0 or passed
        slots.append(
            {
                "value": key,
                "label": key,
                "remaining": rem,
                "passed": passed,
                "full": full,
                "limited": rem < 10 and rem > 0 and not passed,
                "selected": selected_time == key if selected_time else False,
            }
        )
    return slots
