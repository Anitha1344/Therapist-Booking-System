from django.db import models

class Therapist(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    charges = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    hospital_name = models.CharField(max_length=200, null=True, blank=True)
    available_timings = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.name


        

# Patient model
class Patient(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name

# Booking model
class Booking(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()

    def __str__(self):
        return f"{self.patient.name} -> {self.therapist.name} on {self.appointment_date}"
