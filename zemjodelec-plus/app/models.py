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