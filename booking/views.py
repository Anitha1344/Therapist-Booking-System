from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from .models import Therapist, Patient, Booking
from .forms import TherapistForm, PatientForm, BookingForm, UserRegisterForm

def home(request):
    therapists = Therapist.objects.all()
    return render(request, 'booking/home.html', {'therapists': therapists})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            return redirect('home')
    return render(request, 'booking/login.html')

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'booking/register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@staff_member_required
def admin_dashboard(request):
    therapists = Therapist.objects.all()
    patients = Patient.objects.all()
    bookings = Booking.objects.all()
    return render(request, 'booking/admin_dashboard.html', {
        'therapists': therapists,
        'patients': patients,
        'bookings': bookings
    })

@login_required
def therapist_profile(request, therapist_id):
    therapist = get_object_or_404(Therapist, id=therapist_id)
    return render(request, 'booking/therapist_profile.html', {'therapist': therapist})

@login_required
def appointment_history(request):
    if hasattr(request.user, 'patient'):
        bookings = Booking.objects.filter(patient=request.user.patient)
    else:
        bookings = Booking.objects.none()
    return render(request, 'booking/appointment_history.html', {'bookings': bookings})

def register_therapist(request):
    if request.method == 'POST':
        form = TherapistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TherapistForm()
    return render(request, 'booking/register_therapist.html', {'form': form})

def register_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PatientForm()
    return render(request, 'booking/register_patient.html', {'form': form})

@login_required
def book_appointment(request):
    therapists = Therapist.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        therapist_id = request.POST.get("therapist")
        date = request.POST.get("date")
        time = request.POST.get("time")

        therapist = get_object_or_404(Therapist, id=therapist_id)

        patient, created = Patient.objects.get_or_create(
            email=email,
            defaults={'name': name, 'phone': phone}
        )

        if not created:
            patient.name = name
            patient.phone = phone
            patient.save()

        booking = Booking.objects.create(
            therapist=therapist,
            patient=patient,
            appointment_date=date,
            appointment_time=time
        )

        return redirect('booking_success', booking_id=booking.id)

    return render(request, "booking/book.html", {"therapists": therapists})

def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'booking/booking_success.html', {
        'name': booking.patient.name,
        'therapist': booking.therapist,
        'date': booking.appointment_date,
        'time': booking.appointment_time
    })
def book_appointment_specific(request, therapist_id):
    therapist = get_object_or_404(Therapist, id=therapist_id)
    therapists = Therapist.objects.all()
    return render(request, "booking/book.html", {
        "therapists": therapists,
        "selected_therapist": therapist
    })