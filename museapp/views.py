from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db import transaction
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Profile, Workshop


# User Registration

def signup_view(request):

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        phone_number = request.POST.get('phone', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([username, email, phone_number, password, confirm_password]):

            messages.error(request, "All fields are required")

        elif password != confirm_password:

            messages.error(request, "Passwords do not match")

        elif User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists")

        elif User.objects.filter(email__iexact=email).exists():

            messages.error(request, "Email already exists")

        else:

            with transaction.atomic():

                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )

                Profile.objects.create(
                    user=user,
                    phone_number=phone_number,
                    role='user'
                )

            messages.success(request, "Registration successful")

            return redirect('login')

    return render(request, 'signup.html')


# Home Page

def home_view(request):

    return render(request, 'home.html')


# Login

def login_view(request):

    error = None

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # Admin Login

            if user.is_superuser:

                return redirect('admin_page')

            # Artifact Manager Login

            elif Profile.objects.filter(
                user=user,
                role='artifact_manager'
            ).exists():

                return redirect('artifactmanager')

            # Registered User Login

            else:

                return redirect('user_module')

        else:

            error = "Username or password is incorrect"

    return render(request, 'login.html', {
        'error': error
    })


# Artifact Page

def artifact_view(request):

    return render(request, 'artifact_model.html')


# User Page

@login_required(login_url='login')
def user_module(request):

    return render(request, 'user_page.html', {
        'logged_in': True
    })


# Admin Page

@login_required(login_url='login')
def admin_view(request):

    if not request.user.is_superuser:

        return redirect('login')

    if request.method == "POST":

        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        phone_number = request.POST.get('phone_number', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([
            full_name,
            username,
            email,
            phone_number,
            password,
            confirm_password
        ]):

            messages.error(request, "All fields are required")

        elif password != confirm_password:

            messages.error(request, "Passwords do not match")

        elif User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists")

        elif User.objects.filter(email__iexact=email).exists():

            messages.error(request, "Email already exists")

        else:

            with transaction.atomic():

                user = User.objects.create_user(
                    first_name=full_name,
                    username=username,
                    email=email,
                    password=password
                )

                Profile.objects.create(
                    user=user,
                    phone_number=phone_number,
                    role='artifact_manager'
                )

            messages.success(
                request,
                "Artifact Manager created successfully"
            )

        return redirect('admin_page')

    managers = Profile.objects.filter(
        role='artifact_manager'
    )

    return render(request, 'admin_page.html', {
        'managers': managers
    })


# View Registered Users

@login_required(login_url='login')
def view_user(request):

    if not request.user.is_superuser:

        return redirect('login')

    users = Profile.objects.filter(
        role='user',
        user__is_superuser=False
    )

    return render(request, 'view_user.html', {
        'users': users
    })


# Exhibition Page

@login_required(login_url='login')
def exhibition_view(request):

    if not request.user.is_superuser:

        return redirect('login')

    return render(request, 'exhibition.html')


# Exhibition Party Application Page

@login_required(login_url='login')
def exhibition_party_view(request):

    return render(request, 'exhibition_party.html')


# Exhibition Homepage

def exibition_homepage(request):

    return render(request, 'exibition_homepage.html')


# Admin Workshop Management

@user_passes_test(
    lambda user: user.is_superuser,
    login_url='login'
)
def workshop_management(request):

    if request.method == "POST":

        Workshop.objects.create(

            workshop_name=request.POST.get('workshop_name'),

            description=request.POST.get('description'),

            image=request.FILES.get('image', ''),

            instructor=request.POST.get('instructor'),

            date=request.POST.get('date'),

            time=request.POST.get('time'),

            duration=request.POST.get('duration'),

            venue=request.POST.get('venue'),

            fee=request.POST.get('fee'),

            capacity=request.POST.get('capacity')

        )

        messages.success(request, "Workshop created successfully")

        return redirect('workshop_management')

    workshops = Workshop.objects.all()

    return render(request, 'workshop_management.html', {
        'workshops': workshops
    })


# User Workshop Homepage

@login_required(login_url='login')
def workshop_homepage(request):

    workshops = Workshop.objects.all()

    return render(request, 'workshop_homepage.html', {
        'workshops': workshops
    })

# Report Management

@user_passes_test(
    lambda user: user.is_superuser,
    login_url='login'
)
def report_view(request):

    total_users = Profile.objects.filter(role='user').count()

    total_managers = Profile.objects.filter(
        role='artifact_manager'
    ).count()

    total_workshops = Workshop.objects.count()

    return render(request, 'report.html', {
        'total_users': total_users,
        'total_managers': total_managers,
        'total_workshops': total_workshops
    })