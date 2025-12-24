from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

# Optional: agar future me Profile model add kare
# from .models import Profile

admin.site.unregister(User)
admin.site.register(User, UserAdmin)
