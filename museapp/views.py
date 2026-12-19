from django.shortcuts import redirect, render
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction
from .models import Profile


def signup_view(request):
    if request.method == "POST":

        username = request.POST.get('username')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        user = User.objects.create_user(
                            username=username,
                            email=email,
                            password=password
                        )

        Profile.objects.create(
            user=user,
            phone_number=phone_number
        )

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, 'signup.html')


def home_view(request):
    return render(request, "home.html")

def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)

            # Admin login
            if user.is_superuser:
                return render(request, "admin_page.html", {"logged_in": True})

            # Registered user login
            else:
                return render(request, "user_page.html", {"logged_in": True})

        error = "Username or password is incorrect."

    return render(request, "login.html", {"error": error})


def admin_view(request):
    return render(request, 'admin_page.html')
def artifact_view(request):
    return render(request, "artifact_detail.html")
def user_module(request):
    return render(request, 'user_module.html')