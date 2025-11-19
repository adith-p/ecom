from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver
from .models import User, UserProfile, SellerProfile
from django.conf import settings


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def set_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == "seller":
            SellerProfile.objects.create(user=instance)
        elif instance.role == "user":
            UserProfile.objects.create(user=instance)
