from django.shortcuts import render

from alpha.models import Appointment, Patient, Doctor


# Create your views here.

def list_appointments(request):
    print("list appointments view is called...")

    appointments = Appointment.objects.all()

    context = {
        'appointments': appointments
    }

    return render(request, "alpha/appointments.html", context=context)


def list_patient_appointments(request, patient_id):
    print("list patient appointments view is called...")

    patient = Patient.objects.get(id=patient_id)
    print(patient)
    appointments = Appointment.objects.filter(patient_id=patient)
    print(appointments)

    context = {
        'appointments': appointments
    }

    return render(request, "alpha/appointments.html", context=context)

def list_doctor_appointments(request, doctor_id):
    print("list patient appointments view is called...")

    doctor = Doctor.objects.get(id=doctor_id)
    print(doctor)

    appointments = Appointment.objects.filter(doctor=doctor)

    context = {
        'appointments': appointments
    }

    return render(request, "alpha/appointments.html", context=context)

def list_patients(request):
    print("list patienst view is called...")

    patients = Patient.objects.all()


    context = {
        'patients': patients,
    }

    return render(request, "alpha/patients.html", context=context)

def list_doctors(request):
    print("list list_doctors view is called...")

    doctors = Doctor.objects.all()

    context = {
        'doctors': doctors
    }

    return render(request, "alpha/doctors.html", context=context)