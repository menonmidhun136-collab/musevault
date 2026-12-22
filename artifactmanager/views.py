from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction, IntegrityError
from django.contrib.admin.views.decorators import staff_member_required
from .models import artifactmanager


@staff_member_required(login_url='login')
def artifactmanager_view(request):

    if request.method == "POST":

        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([full_name, username, email,
                    password, confirm_password]):

            messages.error(request, "All fields are required")

        elif password != confirm_password:

            messages.error(request, "Passwords do not match")

        elif User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists")

        elif User.objects.filter(email__iexact=email).exists():

            messages.error(request, "Email already exists")

        else:

            try:

                with transaction.atomic():

                    user = User.objects.create_user(
                        username=username,
                        email=email,
                        password=password
                    )

                    artifactmanager.objects.create(
                        user=user,
                        full_name=full_name
                    )

            except IntegrityError:

                messages.error(request, "Registration failed. Check the details.")

            else:

                messages.success(
                    request,
                    "Artifact Manager registered successfully"
                )

                return redirect('artifactmanager')

    managers = artifactmanager.objects.all()

    return render(request, 'artifactmanager.html', {
        'managers': managers
    })