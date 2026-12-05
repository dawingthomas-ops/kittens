import uuid

from django import forms

from core.forms import HoneypotMixin
from .models import Reservation


class ReservationForm(HoneypotMixin, forms.ModelForm):
    submission_key = forms.UUIDField(widget=forms.HiddenInput, initial=uuid.uuid4)

    class Meta:
        model = Reservation
        fields = [
            "full_name", "email", "phone", "shipping_city", "shipping_state", "message",
        ]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 4, "maxlength": 1000}),
        }
        labels = {
            "full_name": "Name",
            "phone": "Phone (optional)",
            "shipping_state": "State",
            "message": "Comment (optional)",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.add_honeypot()
        self.fields["full_name"].widget.attrs.update({"autocomplete": "name"})
        self.fields["email"].widget.attrs.update({"autocomplete": "email"})
        self.fields["phone"].widget.attrs.update({"autocomplete": "tel", "inputmode": "tel"})
        self.fields["shipping_city"].widget.attrs.update({"autocomplete": "address-level2"})
        self.fields["shipping_state"].widget.attrs.update({"autocomplete": "address-level1"})


class ReservationAdminForm(forms.ModelForm):
    """Used by the staff dashboard, where status and notes are editable."""

    class Meta:
        model = Reservation
        fields = [
            "status", "full_name", "email", "phone", "contact_preference", "shipping_city", "shipping_state",
            "delivery_method", "message", "admin_notes",
        ]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 3}),
            "admin_notes": forms.Textarea(attrs={"rows": 4}),
        }
