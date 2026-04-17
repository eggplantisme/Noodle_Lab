from django import forms

from .models import Order


class CheckoutForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={"class": "input", "placeholder": "you@example.com", "autocomplete": "email"}
        ),
    )
    phone = forms.CharField(
        required=False,
        max_length=40,
        widget=forms.TextInput(
            attrs={"class": "input", "placeholder": "Optional — +31 …", "autocomplete": "tel"}
        ),
    )
    fulfillment = forms.ChoiceField(
        choices=Order.Fulfillment.choices,
        widget=forms.RadioSelect,
        initial=Order.Fulfillment.PICKUP,
    )
    delivery_address = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "input",
                "rows": 3,
                "placeholder": "Street, postal code, city (only for delivery)",
            }
        ),
    )
    payment_method = forms.ChoiceField(
        choices=Order.PaymentMethod.choices,
        widget=forms.Select(attrs={"class": "input"}),
    )

    def clean(self):
        data = super().clean()
        if not data:
            return data
        if data.get("fulfillment") == Order.Fulfillment.DELIVERY:
            addr = (data.get("delivery_address") or "").strip()
            if not addr:
                raise forms.ValidationError(
                    {"delivery_address": "Please enter a delivery address, or choose pickup."}
                )
        return data
