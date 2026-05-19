from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.http import HttpRequest
from .forms import RegisterForm, LoginForm
from django.contrib.auth.decorators import login_required

def register_view(request: HttpRequest):
    if request.method == "POST":
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Akkount muvofaqiyatli ochildi!!")
            return redirect('login')
    else:
        form = RegisterForm()
    context = {
        'form': form
    }
    return render(request, 'userapp/register.html', context)

def login_view(request: HttpRequest):
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Hush kelibsiz {user.username} zoti oliylari!!!")
            return redirect('home')
    else:
        form = LoginForm()
    context = {
        "form": form
    }
    return render(request, 'userapp/login.html', context)

@login_required(login_url='login')
def logout_view(request: HttpRequest):
    logout(request)
    messages.warning(request, "Hisobdan chiqib ketdingiz!!!")
    return redirect("login")