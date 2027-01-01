from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the demo login and sample data (idempotent; runs on every deploy)."

    def handle(self, *args, **options):
        User = get_user_model()
        user, _ = User.objects.get_or_create(
            username="demo",
            defaults={"is_staff": True, "is_superuser": True, "first_name": "Demo", "email": "demo@example.com"},
        )
        user.set_password("Demo@2026")
        user.is_staff = True
        user.is_superuser = True
        user.save()
        self.seed()
        self.stdout.write("Demo login ready: demo / Demo@2026. Seed data present.")

    def seed(self):

        from decimal import Decimal
        from datetime import date

        from app import models
        if models.Room.objects.exists() or models.Guest.objects.exists() or models.Booking.objects.exists():
            return
        rooms = [
            ("101", "SINGLE", "2500.00", "AVAILABLE"),
            ("102", "SINGLE", "2500.00", "OCCUPIED"),
            ("103", "DOUBLE", "3800.00", "AVAILABLE"),
            ("104", "DOUBLE", "3800.00", "OCCUPIED"),
            ("201", "DOUBLE", "4200.00", "MAINTENANCE"),
            ("202", "SUITE", "6500.00", "AVAILABLE"),
            ("203", "SUITE", "7000.00", "AVAILABLE"),
            ("204", "SINGLE", "2700.00", "AVAILABLE"),
        ]
        by_no = {}
        for number, kind, rate, status in rooms:
            by_no[number] = models.Room.objects.create(number=number, room_type=kind, rate=Decimal(rate), status=status)
        guests = [
            ("Rohan Kapoor", "+91 98765 70001", "rohan.kapoor@example.com", "Mumbai"),
            ("Sara Fernandes", "+91 98765 70002", "sara.f@example.com", "Goa"),
            ("Aditya Menon", "+91 98765 70003", "aditya.menon@example.com", "Kochi"),
            ("Lakshmi Bhat", "+91 98765 70004", "lakshmi.bhat@example.com", "Mangaluru"),
            ("Dev Malhotra", "+91 98765 70005", "dev.malhotra@example.com", "Delhi"),
            ("Tara Joshi", "+91 98765 70006", "tara.joshi@example.com", "Pune"),
        ]
        guest = {}
        for name, phone, email, city in guests:
            guest[name] = models.Guest.objects.create(name=name, phone=phone, email=email, city=city)
        bookings = [
            ("Rohan Kapoor", "101", date(2027, 1, 3), date(2027, 1, 6), "BOOKED"),
            ("Sara Fernandes", "102", date(2026, 12, 29), date(2027, 1, 2), "CHECKED_IN"),
            ("Aditya Menon", "104", date(2026, 12, 30), date(2027, 1, 3), "CHECKED_IN"),
            ("Lakshmi Bhat", "202", date(2027, 1, 10), date(2027, 1, 13), "BOOKED"),
            ("Dev Malhotra", "103", date(2026, 12, 20), date(2026, 12, 24), "CHECKED_OUT"),
            ("Tara Joshi", "204", date(2027, 1, 15), date(2027, 1, 16), "CANCELLED"),
        ]
        for name, number, check_in, check_out, status in bookings:
            models.Booking.objects.create(
                guest=guest[name], room=by_no[number], check_in=check_in, check_out=check_out, status=status,
            )
