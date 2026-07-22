from django import forms
from .models import CustomUser
from django.core.exceptions import ValidationError
from django.contrib.auth import authenticate, login
import re

class RegisterForm(forms.ModelForm):
    confirm_password = forms.CharField()
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'username', 'year', 'password']

    def clean_username(self):
        username = self.cleaned_data.get('username')

        if len(username) < 8:
            raise ValidationError('username 8 ta belgidan kam bomasin')

        if username[0].isdigit():
            raise ValidationError('son bilan boshlanmasin')

        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            raise ValidationError("Username'da faqat lotin harflari, raqamlar va '_' ishlatilishi mumkin!")

        return username

    def clean_password(self):
        password = self.cleaned_data.get('password')


        if len(password) < 8:
            raise ValidationError("Parol kamida 8 ta belgidan iborat bo'lishi kerak!")


        if password[0].isdigit():
            raise ValidationError("Parol raqam bilan boshlanishi mumkin emas!")

        return password

    def clean(self):
        data = super().clean()
        password = data.get('password')
        confirm_password = data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise ValidationError('parollar mos emas')
        
        return data

class LoginForm(forms.Form):

    username = forms.CharField()
    password = forms.CharField()


    def clean(self):
        data = super().clean()

        username = data.get('username')
        password = data.get('password')

        user = authenticate(username=username, password=password)

        if not user:
            raise ValidationError('Parol yoki username xato')

        return data
    