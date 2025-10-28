from __future__ import annotations

from django import forms


class CheckoutForm(forms.Form):
    full_name = forms.CharField(max_length=200, label="Full name")
    email = forms.EmailField(label="Email")
    phone = forms.CharField(max_length=20, label="Phone")
    address = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), label="Address")
    city = forms.CharField(max_length=120, label="City")
    pincode = forms.CharField(max_length=20, label="Pincode")
