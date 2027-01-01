from decimal import Decimal

from django.db import models
from django.utils import timezone


class Room(models.Model):
    class Type(models.TextChoices):
        SINGLE = "SINGLE", "Single"
        DOUBLE = "DOUBLE", "Double"
        SUITE = "SUITE", "Suite"

    class Status(models.TextChoices):
        AVAILABLE = "AVAILABLE", "Available"
        OCCUPIED = "OCCUPIED", "Occupied"
        MAINTENANCE = "MAINTENANCE", "Maintenance"

    number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=10, choices=Type.choices, default=Type.SINGLE)
    rate = models.DecimalField(max_digits=10, decimal_places=2, help_text="Nightly rate in INR")
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.AVAILABLE)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return "Room %s (%s)" % (self.number, self.get_room_type_display())

    @property
    def rate_display(self):
        return "₹%s" % f"{self.rate:,.2f}"


class Guest(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    city = models.CharField(max_length=80, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Booking(models.Model):
    class Status(models.TextChoices):
        BOOKED = "BOOKED", "Booked"
        CHECKED_IN = "CHECKED_IN", "Checked in"
        CHECKED_OUT = "CHECKED_OUT", "Checked out"
        CANCELLED = "CANCELLED", "Cancelled"

    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField(default=timezone.localdate)
    check_out = models.DateField(default=timezone.localdate)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.BOOKED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-check_in", "-pk"]

    def __str__(self):
        if not self.pk:
            return "New booking"
        return "Booking #%d - %s" % (self.pk, self.guest.name)

    @property
    def nights(self):
        if self.check_in and self.check_out:
            return max(1, (self.check_out - self.check_in).days)
        return 1

    @property
    def total(self):
        return self.room.rate * self.nights

    @property
    def total_display(self):
        return "₹%s" % f"{self.total:,.2f}"
