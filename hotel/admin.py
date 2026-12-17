from django.contrib import admin
from .models import Booking, Room

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("title", "room_type", "price_per_night", "capacity", "is_active")
    list_filter = ("room_type", "is_active")
    search_fields = ("title", "description")

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("guest_name", "phone", "room", "checkin", "checkout", "guests", "total_price", "status")
    list_filter = ("status", "room", "checkin")
    search_fields = ("guest_name", "phone")
    date_hierarchy = "checkin"
    readonly_fields = ("created_at", "total_price")
