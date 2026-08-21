from django.urls import path
from alpha import views

urlpatterns = [
    path('appointments-v1/', views.list_appointments, name="appointments"),
    path('patient-appointments/<int:patient_id>', views.list_patient_appointments, name="patient_appointments"),
    path('appointments/doctor/<int:doctor_id>', views.list_doctor_appointments),
    path('patients/', views.list_patients),
    path('doctors/', views.list_doctors),
]
