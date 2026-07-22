from django.shortcuts import render, redirect
from .models import CustomUser
from django.views import View
from .forms import RegisterForm, LoginForm
from django.contrib.auth import authenticate, login
from django.core.exceptions import ValidationError


def home(request):
    return render(request, 'home.html')

class RegisterView(View):

    def get(self, request):
        form = RegisterForm()
        return render(request, 'accounts/register.html', context={'form':form})


    def post(self, request):
        
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('home')

        return render(request, 'accounts/register.html', context={'form':form})

    
class LoginView(View):

    def get(self, request):
        form = LoginForm()
        return render(request, 'accounts/login.html', context={'form':form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('home')
            else:
    
                form.add_error(None, 'Parol yoki username xato')

    
        return render(request, 'accounts/login.html', context={'form': form})
