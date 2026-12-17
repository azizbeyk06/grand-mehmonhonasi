from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

class Room(models.Model):
    ROOM_TYPES = [
        ("standard", "Standart"),
        ("deluxe", "Deluxe"),
        ("suite", "Lyuks"),
    ]
    title = models.CharField("Xona nomi", max_length=100)
    room_type = models.CharField("Xona turi", max_length=20, choices=ROOM_TYPES, unique=True)
    description = models.TextField("Tavsif", blank=True)
    price_per_night = models.PositiveIntegerField("Bir kecha narxi (so'm)")
    capacity = models.PositiveSmallIntegerField("Sig'imi", default=2)
    image_url = models.URLField("Rasm manzili", blank=True)
    is_active = models.BooleanField("Faol", default=True)

    class Meta:
        verbose_name = "Xona turi"
        verbose_name_plural = "Xonalar"
        ordering = ["price_per_night"]

    def __str__(self):
        return f"{self.title} — {self.price_per_night:,} so'm"

class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Kutilmoqda"),
        ("confirmed", "Tasdiqlangan"),
        ("cancelled", "Bekor qilingan"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="hotel_bookings")
    guest_name = models.CharField("Mehmon ismi", max_length=120)
    phone = models.CharField("Telefon", max_length=24)
    room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name="bookings")
    checkin = models.DateField("Kelish sanasi")
    checkout = models.DateField("Ketish sanasi")
    guests = models.PositiveSmallIntegerField("Mehmonlar soni")
    total_price = models.PositiveBigIntegerField("Umumiy narx (so'm)")
    status = models.CharField("Holat", max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField("Yaratilgan vaqt", auto_now_add=True)

    class Meta:
        verbose_name = "Bron"
        verbose_name_plural = "Bronlar"
        ordering = ["-created_at"]

    def clean(self):
        errors = {}
        if self.checkin and self.checkout:
            if self.checkin < timezone.localdate():
                errors["checkin"] = "Kelish sanasi bugundan oldin bo'lishi mumkin emas."
            if self.checkout <= self.checkin:
                errors["checkout"] = "Ketish sanasi kelish sanasidan keyin bo'lishi kerak."
            if self.room_id and self.status != "cancelled":
                overlap = Booking.objects.filter(
                    room_id=self.room_id,
                    status__in=["pending", "confirmed"],
                    checkin__lt=self.checkout,
                    checkout__gt=self.checkin,
                )
                if self.pk:
                    overlap = overlap.exclude(pk=self.pk)
                if overlap.exists():
                    errors["room"] = "Tanlangan sanalarda bu xona band."
        if self.room_id and self.guests and self.guests > self.room.capacity:
            errors["guests"] = f"Bu xona ko'pi bilan {self.room.capacity} kishiga mo'ljallangan."
        if errors:
            raise ValidationError(errors)

    @property
    def nights(self):
        return (self.checkout - self.checkin).days

    def __str__(self):
        return f"{self.guest_name} — {self.room.title} ({self.checkin})"
