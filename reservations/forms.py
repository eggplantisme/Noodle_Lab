from django import forms
from django.utils import timezone

from .constants import TIME_SLOTS
from .models import Reservation
from .services import TZ, is_slot_passed, remaining_seats_for_slot, slot_display

GUEST_CHOICES = [(i, f"{i} guest{'s' if i != 1 else ''}") for i in range(1, 13)]

PHONE_WIDGET_ATTRS = {
    "class": "input",
    "inputmode": "numeric",
    "pattern": "[0-9]*",
    "autocomplete": "tel",
}


def digits_only(value: str) -> str:
    return "".join(ch for ch in (value or "") if ch.isdigit())


class ReservationForm(forms.ModelForm):
    time = forms.ChoiceField(widget=forms.HiddenInput())
    # Model would infer IntegerField; Select needs a real choice field so options render.
    guests = forms.TypedChoiceField(
        coerce=int,
        choices=GUEST_CHOICES,
        widget=forms.Select(attrs={"class": "input"}),
    )

    class Meta:
        model = Reservation
        fields = ["name", "tel", "guests", "date", "time"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date", "class": "input"}),
            "name": forms.TextInput(attrs={"class": "input", "placeholder": "Your name"}),
            "tel": forms.TextInput(
                attrs={**PHONE_WIDGET_ATTRS, "placeholder": "0612345678"}
            ),
        }

    def __init__(self, *args, min_date=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["time"].choices = [(slot_display(t), slot_display(t)) for t in TIME_SLOTS]
        if min_date is not None:
            self.fields["date"].widget.attrs["min"] = min_date.isoformat()

    def clean_tel(self):
        tel = digits_only(self.cleaned_data.get("tel", ""))
        if not tel:
            raise forms.ValidationError("Enter a phone number using digits only.")
        return tel

    def clean_time(self):
        raw = self.cleaned_data["time"]
        for t in TIME_SLOTS:
            if slot_display(t) == raw:
                return t
        raise forms.ValidationError("Invalid time slot.")

    def clean(self):
        cleaned = super().clean()
        if not cleaned:
            return cleaned
        d = cleaned.get("date")
        t = cleaned.get("time")
        guests = cleaned.get("guests")
        today = timezone.now().astimezone(TZ).date()
        if d and d < today:
            raise forms.ValidationError({"date": "Choose today or a future date."})
        if d and t and is_slot_passed(d, t):
            raise forms.ValidationError({"time": "This time slot is no longer available."})
        if d and t and guests:
            rem = remaining_seats_for_slot(d, t)
            if guests > rem:
                raise forms.ValidationError(
                    {"guests": f"Only {rem} seat{'s' if rem != 1 else ''} left for this time."}
                )
        return cleaned


class StatusLookupForm(forms.Form):
    tel = forms.CharField(
        max_length=40,
        widget=forms.TextInput(
            attrs={**PHONE_WIDGET_ATTRS, "placeholder": "Phone number on the booking"}
        ),
    )

    def clean_tel(self):
        tel = digits_only(self.cleaned_data.get("tel", ""))
        if not tel:
            raise forms.ValidationError("Enter a phone number using digits only.")
        return tel
