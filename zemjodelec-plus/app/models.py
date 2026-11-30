from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

# Create your models here.

class Farm(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='farms')
    name = models.CharField(max_length=100)
    latitude = models.FloatField(validators=[MinValueValidator(-90), MaxValueValidator(90)])
    longitude = models.FloatField(validators=[MinValueValidator(-180), MaxValueValidator(180)])

    crop = models.CharField(max_length=100, blank=True)
    growth_stage = models.CharField(max_length=100, blank=True)
    planting_date = models.DateField(blank=True, null=True)
    setup = models.CharField(max_length=200, blank=True)
    irrigation = models.CharField(max_length=200, blank=True)
    previous_crop = models.CharField(max_length=200, blank=True)
    recent_treatments = models.TextField(blank=True)
    symptoms = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def farm_payload(self):
        data = {
            "crop": self.crop,
            "growth_stage": self.growth_stage,
            "planting_date": self.planting_date.isoformat() if self.planting_date else None,
            "setup": self.setup,
            "irrigation": self.irrigation,
            "previous_crop": self.previous_crop,
            "recent_treatments": self.recent_treatments,
            "symptoms": self.symptoms,
        }
        cleaned = {key: value for key, value in data.items() if value not in (None, "")}
        return cleaned or None

    def soil_payload(self):
        try:
            return self.soil_override.payload()
        except SoilOverride.DoesNotExist:
            return None

class SoilOverride(models.Model):
    farm = models.OneToOneField(Farm, on_delete=models.CASCADE, related_name='soil_override')
    ph = models.FloatField(validators=[MinValueValidator(3), MaxValueValidator(10)], blank=True)
    soil_type = models.CharField(max_length=100, blank=True)

    class DrainageType(models.TextChoices):
        POOR = 'poor', 'Poor'
        MODERATE = 'moderate', 'Moderate'
        GOOD = 'good', 'Good'

    drainage = models.CharField(max_length=100, choices=DrainageType.choices, blank=True)

    tested_at = models.DateField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Soil override for: {self.farm}'

    def payload(self):
        data = {
            "ph": self.ph,
            "soil_type": self.soil_type,
            "drainage": self.drainage,
        }
        cleaned = {key: value for key, value in data.items() if value not in (None, "")}
        return cleaned or None

class Conversation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='conversations')
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='conversations')

    title = models.CharField(max_length=100, blank=True)

    class Language(models.TextChoices):
        ENGLISH = 'en', 'English'
        MACEDONIAN = 'mk', 'Македонски'

    language = models.CharField(max_length=100, choices=Language.choices, default=Language.MACEDONIAN)

    include_farm_data = models.BooleanField(default=False)
    include_soil_override = models.BooleanField(default=False)
    context_sent = models.JSONField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return self.title or self.farm.name

    @property
    def is_started(self):
        return self.messages.exists()

    def history(self):
        history = []

        for message in self.messages.all():
            history.append({'role': message.role, 'content': message.content})

        return history or None

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')

    class Role(models.TextChoices):
        USER = 'user', 'User'
        ASSISTANT = 'assistant', 'Assistant'

    role = models.CharField(max_length=100, choices=Role.choices, default=Role.USER)
    content = models.TextField(blank=True)
    think = models.BooleanField(default=False)

    data_used = models.JSONField(blank=True, null=True)
    warnings = models.JSONField(blank=True, null=True)
    model = models.CharField(max_length=100, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at", "id")

    def __str__(self):
        return f"{self.conversation}, {self.role}, {self.content[:10]}"




