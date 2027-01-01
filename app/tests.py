from datetime import date
from decimal import Decimal

from . import models
from .testkit import BaseAppTests


class HotelTests(BaseAppTests):
    def test_booking_nights_total_and_display(self):
        room = models.Room.objects.get(number="101")
        booking = models.Booking(guest=models.Guest.objects.first(), room=room,
                                 check_in=date(2027, 2, 1), check_out=date(2027, 2, 4))
        self.assertEqual(booking.nights, 3)
        self.assertEqual(booking.total, Decimal("7500.00"))
        self.assertEqual(booking.total_display, "₹7,500.00")

    def test_same_day_booking_counts_as_one_night(self):
        room = models.Room.objects.get(number="101")
        booking = models.Booking(room=room, check_in=date(2027, 2, 1), check_out=date(2027, 2, 1))
        self.assertEqual(booking.nights, 1)

    def test_create_booking_through_form(self):
        self.login()
        guest = models.Guest.objects.first()
        room = models.Room.objects.get(number="103")
        response = self.client.post("/bookings/new/", {
            "guest": guest.pk, "room": room.pk, "check_in": "2027-03-01",
            "check_out": "2027-03-04", "status": "BOOKED",
        })
        self.assertEqual(response.status_code, 302)
        booking = models.Booking.objects.order_by("-pk").first()
        self.assertEqual(booking.nights, 3)
        self.assertEqual(booking.total, room.rate * 3)

    def test_invalid_check_out_date_is_rejected(self):
        self.login()
        guest = models.Guest.objects.first()
        room = models.Room.objects.get(number="103")
        before = models.Booking.objects.count()
        response = self.client.post("/bookings/new/", {
            "guest": guest.pk, "room": room.pk, "check_in": "2027-03-01",
            "check_out": "not-a-date", "status": "BOOKED",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(models.Booking.objects.count(), before)
