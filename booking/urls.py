from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('therapist/<int:therapist_id>/', views.therapist_profile, name='therapist_profile'),
    path('appointment-history/', views.appointment_history, name='appointment_history'),
    path('register/therapist/', views.register_therapist, name='register_therapist'),
    path('register/patient/', views.register_patient, name='register_patient'),
    path('book/', views.book_appointment, name='book_appointment'),
    path('booking/success/<int:booking_id>/', views.booking_success, name='booking_success'),
]