from django import forms
from .models import Therapist, Patient, Booking

# Therapist registration form
class TherapistForm(forms.ModelForm):
    class Meta:
        model = Therapist
        fields = '__all__'

# Patient registration form
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'

# Booking form
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'
