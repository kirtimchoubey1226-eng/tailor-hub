from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Shop, Order

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "is_tailor"]

class ShopForm(forms.ModelForm):
    class Meta:
        model = Shop
        exclude = ["owner"]

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["details"]

class UpdateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["status", "price", "advance_paid", "due_date"]
        widgets = {"due_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}
