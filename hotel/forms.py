from django import forms
from django.utils import timezone
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ("guest_name", "phone", "room", "checkin", "checkout", "guests")
        widgets = {
            "guest_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ism va familiya"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "+998 XX XXX XX XX"}),
            "room": forms.Select(attrs={"class": "form-select"}),
            "checkin": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "checkout": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "guests": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 10}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["room"].queryset = self.fields["room"].queryset.filter(is_active=True)
        self.fields["checkin"].widget.attrs["min"] = timezone.localdate().isoformat()
        self.fields["checkout"].widget.attrs["min"] = timezone.localdate().isoformat()

    def clean(self):
        cleaned = super().clean()
        start, end = cleaned.get("checkin"), cleaned.get("checkout")
        if start and end and end <= start:
            self.add_error("checkout", "Ketish sanasi kelish sanasidan keyin bo'lishi kerak.")
        return cleaned
