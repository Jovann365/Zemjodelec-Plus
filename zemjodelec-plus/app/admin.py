from django.contrib import admin

# Register your models here.
from .models import Farm, SoilOverride

class SoilOverrideInline(admin.StackedInline):
    model = SoilOverride
    extra = 0
    max_num = 1

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "crop", "latitude", "longitude")
    inlines = (SoilOverrideInline,)