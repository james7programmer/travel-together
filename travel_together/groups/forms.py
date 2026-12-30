from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import TravelGroup, ChatMessage
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ("username","email","password1","password2")
class GroupForm(forms.ModelForm):
    class Meta:
        model = TravelGroup
        fields = ("name","destination","travel_date","category","description","visibility")
        widgets = {"travel_date": forms.DateInput(attrs={"type":"date"})}
class ChatForm(forms.ModelForm):
    class Meta:
        model = ChatMessage
        fields = ("message",)
        widgets = {"message": forms.TextInput(attrs={"placeholder":"Write a message…"})}
