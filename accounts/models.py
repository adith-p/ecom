from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class User(AbstractUser):
    ROLE_CHOICES = (("seller", "Seller"), ("buyer", "Buyer"))
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def is_buyer(self):
        return self.role == "buyer"

    def is_seller(self):
        return self.role == "seller"


class UserProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="user_profile"
    )
    shipping_address = models.TextField(blank=True)

    def __str__(self):
        return self.user.username


class SellerProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="seller_profile"
    )
    gst_number = models.CharField(max_length=12)

    def __str__(self):
        return self.user.username
