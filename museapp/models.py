from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    role = models.CharField(max_length=30, default="user")


class Workshop(models.Model):
    workshop_name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='workshops/', blank=True)
    instructor = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    duration = models.CharField(max_length=50)
    venue = models.CharField(max_length=200)
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveIntegerField()