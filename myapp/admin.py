from django.contrib import admin
from .models import *

@admin.register(User)
class ShowUsers(admin.ModelAdmin):
    list_display = ["username", "email", "phone", "password", "timestamp"]