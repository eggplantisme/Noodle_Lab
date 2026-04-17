from datetime import datetime

from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from .constants import MAX_SEATS_PER_SLOT
from .forms import ReservationForm, StatusLookupForm
from .models import Reservation
from .services import TZ, expire_pending_reservations, time_slots_context


def reserve(request):
    expire_pending_reservations()
    today = timezone.now().astimezone(TZ).date()
    get_date = request.GET.get("date")
    if get_date:
        try:
            grid_date = datetime.strptime(get_date, "%Y-%m-%d").date()
        except ValueError:
            grid_date = today
    else:
        grid_date = today

    if request.method == "POST":
        form = ReservationForm(request.POST, min_date=today)
        slot_date = request.POST.get("date") or ""
        try:
            parsed_date = datetime.strptime(slot_date, "%Y-%m-%d").date() if slot_date else grid_date
        except ValueError:
            parsed_date = grid_date
        selected = request.POST.get("time") or "18:00"
        slots = time_slots_context(selected, parsed_date)
        if form.is_valid():
            res = form.save(commit=False)
            res.status = Reservation.Status.PENDING
            res.save()
            messages.success(
                request,
                "Your table request was submitted. We will confirm shortly — check status with your phone number.",
            )
            return redirect(reverse("reservations:success", kwargs={"pk": res.pk}))
    else:
        selected = "18:00"
        form = ReservationForm(
            initial={"date": grid_date, "guests": 2, "time": selected},
            min_date=today,
        )
        slots = time_slots_context(selected, grid_date)

    return render(
        request,
        "reservations/reserve.html",
        {
            "form": form,
            "slots": slots,
            "grid_date": grid_date,
            "max_seats": MAX_SEATS_PER_SLOT,
        },
    )


def reserve_success(request, pk):
    expire_pending_reservations()
    res = Reservation.objects.filter(pk=pk).first()
    return render(request, "reservations/success.html", {"reservation": res})


def status_lookup(request):
    expire_pending_reservations()
    results = []
    searched = False
    if request.method == "POST":
        form = StatusLookupForm(request.POST)
        if form.is_valid():
            tel = form.cleaned_data["tel"].strip()
            results = list(Reservation.objects.filter(tel=tel).order_by("-created_at"))
            searched = True
    else:
        form = StatusLookupForm()
    return render(
        request,
        "reservations/status.html",
        {"form": form, "results": results, "searched": searched},
    )


def cancel_reservation(request, pk):
    if request.method != "POST":
        return redirect("reservations:status")
    expire_pending_reservations()
    res = Reservation.objects.filter(pk=pk).first()
    if not res:
        messages.error(request, "Reservation not found.")
        return redirect("reservations:status")
    if res.status not in (Reservation.Status.PENDING, Reservation.Status.CONFIRMED):
        messages.warning(request, "This reservation cannot be cancelled online.")
        return redirect("reservations:status")
    res.status = Reservation.Status.CANCELLED
    res.save(update_fields=["status"])
    messages.success(request, "Reservation cancelled.")
    return redirect("reservations:status")
