from django.contrib import admin
from .models import Therapist, Patient, Booking

# Register your models here
admin.site.register(Therapist)
admin.site.register(Patient)
admin.site.register(Booking)
