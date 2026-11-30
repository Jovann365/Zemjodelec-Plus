from django.contrib import admin

# Register your models here.
from .models import Farm, SoilOverride, Conversation, Message

class SoilOverrideInline(admin.StackedInline):
    model = SoilOverride
    extra = 0
    max_num = 1

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "crop", "latitude", "longitude")
    inlines = (SoilOverrideInline,)

class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    fields = ("role", "content", "think", "model", "created_at")
    readonly_fields = ("created_at",)

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("__str__", "user", "farm", "language", "updated_at")
    list_filter = ("user", "farm")
    inlines = (MessageInline,)




