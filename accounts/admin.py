from django.contrib import admin
from .models import User, SellerProfile, UserProfile

# Register your models here.


admin.site.register(User)
admin.site.register(SellerProfile)
admin.site.register(UserProfile)
