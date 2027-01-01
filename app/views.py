from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from . import models


@login_required
def dashboard(request):
    # Stay totals are computed in Python: nights are derived from the two dates, not stored.
    active = models.Booking.objects.exclude(status=models.Booking.Status.CANCELLED).select_related("room")
    booking_value = sum((b.total for b in active), Decimal("0"))
    stats = [
        {"label": "Rooms available", "value": models.Room.objects.filter(status="AVAILABLE").count(), "hint": "Ready to book"},
        {"label": "Rooms occupied", "value": models.Room.objects.filter(status="OCCUPIED").count(), "hint": "Guests staying now"},
        {"label": "Active bookings", "value": models.Booking.objects.filter(status__in=["BOOKED", "CHECKED_IN"]).count(), "hint": "Booked or checked in"},
        {"label": "Booking value", "value": "₹%s" % f"{booking_value:,.2f}", "hint": "All non-cancelled stays"},
    ]
    return render(request, "dashboard.html", {
        "stats": stats,
        "extra_template": "app/arrivals.html",
        "arrivals": models.Booking.objects.filter(status="BOOKED").select_related("guest", "room").order_by("check_in")[:5],
    })


def extra_urls():
    return []
