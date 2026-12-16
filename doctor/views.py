from django.shortcuts import render, redirect, get_object_or_404
from accounts.decorators import role_required
from accounts.models import User
from pet_owner.models import Pet, MedicalReport
from .models import Appointment


@role_required('doctor')
def doctor_dashboard(request):
    doctor = request.user

    # Pets belonging to pet owners assigned to this doctor
    pets = Pet.objects.filter(owner__head=doctor).values('id', 'name')

    pet_owners = User.objects.filter(role='pet_owner', head=doctor)

    # Upcoming (still pending) appointments
    todays_appointments = Appointment.objects.filter(
        doctor=doctor,
        status="Pending",
    ).order_by('time')

    appointments = Appointment.objects.filter(doctor=doctor).order_by('-date', '-time')

    return render(request, 'doctor/dashboard.html', {
        'doctor': doctor,
        'pet_owners': pet_owners,
        'todays_appointments': todays_appointments,
        'appointments': appointments,
        'pets': pets,
    })


@role_required('doctor')
def pet_reports(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, owner__head=request.user)
    reports = pet.reports.all()

    return render(request, 'doctor/pet_reports.html', {'pet': pet, 'reports': reports})


@role_required('doctor')
def add_report(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, owner__head=request.user)

    if request.method == "POST":
        diagnosis = (request.POST.get("diagnosis") or '').strip()
        if diagnosis:
            MedicalReport.objects.create(
                pet=pet,
                doctor=request.user,
                diagnosis=diagnosis,
                treatment=request.POST.get("treatment"),
                notes=request.POST.get("notes"),
            )
        return redirect('doctor:pet_reports', pet_id=pet.id)

    return render(request, 'doctor/add_report.html', {'pet': pet})


@role_required('doctor')
def appointments_view(request):
    appointments = Appointment.objects.filter(doctor=request.user).order_by('-date', '-time')
    return render(request, 'doctor/appointments.html', {'appointments': appointments})


@role_required('doctor')
def complete_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id, doctor=request.user)
    appointment.status = "Completed"
    appointment.save()
    return redirect('doctor:dashboard')
