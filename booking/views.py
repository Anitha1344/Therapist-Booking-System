from django.shortcuts import render, redirect
from .models import Therapist
from .forms import TherapistForm, PatientForm, BookingForm

# Home page - list therapists
def home(request):
    therapists = Therapist.objects.all()
    return render(request, 'booking/home.html', {'therapists': therapists})

# Register therapist
def register_therapist(request):
    if request.method == 'POST':
        form = TherapistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TherapistForm()
    return render(request, 'booking/register_therapist.html', {'form': form})

# Register patient
def register_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PatientForm()
    return render(request, 'booking/register_patient.html', {'form': form})

# Book a therapist
def book_therapist(request, therapist_id):
    therapist = Therapist.objects.get(id=therapist_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.therapist = therapist
            booking.save()
            return redirect('home')
    else:
        form = BookingForm()
    return render(request, 'booking/book.html', {'form': form, 'therapist': therapist})
