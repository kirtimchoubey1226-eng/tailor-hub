from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_tailor = models.BooleanField("I am a tailor", default=False)

class Shop(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=60)
    area = models.CharField(max_length=60)
    phone = models.CharField(max_length=15)
    services = models.CharField(max_length=200)
    facilities = models.CharField(max_length=200, blank=True)
    new_arrivals = models.TextField(blank=True)

class Order(models.Model):
    STATUS = [(s, s) for s in ["Requested", "Quoted", "Countered", "Agreed", "Stitching", "Ready", "Delivered"]]
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    details = models.TextField()
    price = models.PositiveIntegerField("Price (₹)", null=True, blank=True)
    counter_price = models.PositiveIntegerField(null=True, blank=True)
    advance_paid = models.PositiveIntegerField("Advance paid (₹)", default=0)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="Requested")

    modification = models.TextField(blank=True)
    pickup_at = models.DateTimeField(null=True, blank=True)

    @property
    def step(self):
        return {"Requested": 1, "Quoted": 2, "Countered": 2, "Agreed": 3,
                "Stitching": 4, "Ready": 5, "Delivered": 6}[self.status]

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    priority = models.PositiveSmallIntegerField(default=2, choices=[(1, "Urgent"), (2, "Normal"), (3, "Later")])
    day = models.DateField()
    done = models.BooleanField(default=False)

class Goal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    day = models.DateField()
    text = models.CharField(max_length=160)
