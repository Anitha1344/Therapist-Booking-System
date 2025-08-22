from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register-therapist/', views.register_therapist, name='register_therapist'),
    path('register-patient/', views.register_patient, name='register_patient'),
    path('book/<int:therapist_id>/', views.book_therapist, name='book_therapist'),
]
