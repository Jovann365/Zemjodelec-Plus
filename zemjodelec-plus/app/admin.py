from django.contrib import admin

# Register your models here.
from .models import Farm

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "crop", "latitude", "longitude")