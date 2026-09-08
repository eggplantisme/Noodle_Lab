import hmac

from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST

from reservations.models import Reservation
from reservations.services import expire_pending_reservations
from shop.models import Order

from .decorators import boss_admin_required


def _credentials_match(username: str, password: str) -> bool:
    u_ok = hmac.compare_digest(
        username.encode("utf-8"),
        settings.BOSS_ADMIN_USERNAME.encode("utf-8"),
    )
    p_ok = hmac.compare_digest(
        password.encode("utf-8"),
        settings.BOSS_ADMIN_PASSWORD.encode("utf-8"),
    )
    return u_ok and p_ok


@require_GET
def login_view(request):
    if request.session.get(settings.BOSS_ADMIN_SESSION_KEY):
        return redirect("bossadmin:dashboard")
    return render(request, "bossadmin/login.html")


@require_POST
def login_submit(request):
    username = (request.POST.get("username") or "").strip()
    password = request.POST.get("password") or ""
    if _credentials_match(username, password):
        request.session[settings.BOSS_ADMIN_SESSION_KEY] = True
        request.session.modified = True
        messages.success(request, "Welcome back.")
        return redirect("bossadmin:dashboard")
    messages.error(request, "Invalid login.")
    return render(
        request,
        "bossadmin/login.html",
        {"username_value": username},
        status=401,
    )


@require_POST
@boss_admin_required
def logout_view(request):
    request.session.pop(settings.BOSS_ADMIN_SESSION_KEY, None)
    request.session.modified = True
    messages.info(request, "Logged out.")
    return redirect("bossadmin:login")


@boss_admin_required
def dashboard(request):
    pending_res = Reservation.objects.filter(status=Reservation.Status.PENDING).count()
    recent_orders = Order.objects.all()[:8]
    return render(
        request,
        "bossadmin/dashboard.html",
        {
            "pending_reservations": pending_res,
            "recent_orders": recent_orders,
        },
    )


def _reservation_payload(r: Reservation) -> dict:
    created = timezone.localtime(r.created_at)
    return {
        "id": str(r.pk),
        "status": r.status,
        "status_label": r.get_status_display(),
        "date": r.date.isoformat(),
        "time": r.time.strftime("%H:%M"),
        "name": r.name,
        "tel": r.tel,
        "guests": r.guests,
        "created_at": created.strftime("%Y-%m-%d %H:%M"),
        "confirm_url": reverse("bossadmin:reservation_confirm", kwargs={"pk": r.pk}),
        "decline_url": reverse("bossadmin:reservation_decline", kwargs={"pk": r.pk}),
    }


def _filtered_reservations(request):
    qs = Reservation.objects.all()
    status = request.GET.get("status")
    if status in dict(Reservation.Status.choices):
        qs = qs.filter(status=status)
    else:
        status = ""
    return qs, status


@boss_admin_required
def reservations_list(request):
    expire_pending_reservations()
    qs, status = _filtered_reservations(request)
    return render(
        request,
        "bossadmin/reservations.html",
        {"reservations": qs, "status_filter": status, "status_choices": Reservation.Status.choices},
    )


@require_GET
@boss_admin_required
def reservations_feed(request):
    expire_pending_reservations()
    qs, status = _filtered_reservations(request)
    pending = Reservation.objects.filter(status=Reservation.Status.PENDING)
    payload = {
        "ok": True,
        "status_filter": status,
        "pending_count": pending.count(),
        "items": [_reservation_payload(r) for r in qs],
        "pending": [_reservation_payload(r) for r in pending],
    }
    response = JsonResponse(payload)
    response["Cache-Control"] = "no-store"
    return response


@require_POST
@boss_admin_required
def reservation_confirm(request, pk):
    res = get_object_or_404(Reservation, pk=pk)
    if res.status != Reservation.Status.PENDING:
        messages.warning(request, "Only pending reservations can be confirmed.")
        return redirect("bossadmin:reservations")
    res.status = Reservation.Status.CONFIRMED
    res.save(update_fields=["status"])
    messages.success(request, f"Confirmed reservation for {res.name}.")
    return redirect("bossadmin:reservations")


@require_POST
@boss_admin_required
def reservation_decline(request, pk):
    res = get_object_or_404(Reservation, pk=pk)
    if res.status != Reservation.Status.PENDING:
        messages.warning(request, "Only pending reservations can be declined.")
        return redirect("bossadmin:reservations")
    res.status = Reservation.Status.CANCELLED
    res.save(update_fields=["status"])
    messages.success(request, f"Declined reservation for {res.name}.")
    return redirect("bossadmin:reservations")


@boss_admin_required
def orders_list(request):
    orders = Order.objects.all()
    return render(request, "bossadmin/orders.html", {"orders": orders})


@boss_admin_required
def order_detail(request, pk):
    order = get_object_or_404(
        Order.objects.prefetch_related("lines__product"),
        pk=pk,
    )
    return render(request, "bossadmin/order_detail.html", {"order": order})
