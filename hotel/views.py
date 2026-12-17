from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import BookingForm
from .models import Booking, Room

def home(request):
    rooms = Room.objects.filter(is_active=True)
    return render(request, "hotel/home.html", {"rooms": rooms, "today": timezone.localdate()})

@transaction.atomic
def booking_create(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            if request.user.is_authenticated:
                booking.user = request.user
            booking.total_price = (booking.checkout - booking.checkin).days * booking.room.price_per_night
            try:
                booking.full_clean()
                booking.save()
            except Exception as exc:
                if hasattr(exc, "message_dict"):
                    for messages_list in exc.message_dict.values():
                        for message in messages_list:
                            form.add_error(None, message)
                else:
                    form.add_error(None, "Bronni saqlashda xatolik yuz berdi.")
            else:
                return render(request, "hotel/booking_success.html", {"booking": booking})
    else:
        initial = {}
        room_id = request.GET.get("room")
        if room_id:
            initial["room"] = room_id
        form = BookingForm(initial=initial)
    return render(request, "hotel/booking_form.html", {"form": form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related("room")
    return render(request, "hotel/my_bookings.html", {"bookings": bookings})

@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if request.method == "POST" and booking.status == "pending":
        booking.status = "cancelled"
        booking.save(update_fields=["status"])
        messages.success(request, "Bron bekor qilindi.")
    return redirect("my_bookings")

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("my_bookings")
    else:
        form = UserCreationForm()
    return render(request, "hotel/register.html", {"form": form})
