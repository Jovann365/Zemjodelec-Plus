from django.contrib import admin

# Register your models here.
from .models import Farm, SoilOverride, Conversation

class SoilOverrideInline(admin.StackedInline):
    model = SoilOverride
    extra = 0
    max_num = 1

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "crop", "latitude", "longitude")
    inlines = (SoilOverrideInline,)

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("__str__", "user", "farm", "language", "updated_at")
    list_filter = ("user", "farm")