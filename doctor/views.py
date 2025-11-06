# from django.shortcuts import render
# from django.contrib.auth.decorators import login_required
# from accounts.models import User
# 

# @login_required
# def doctor_dashboard(request):
#     doctor = request.user

#     # Pet owners assigned to this doctor
#     pet_owners = User.objects.filter(role='pet_owner', head=doctor)

#     # Today's Appointments (example filter, modify if needed)
#     todays_appointments = Appointment.objects.filter(doctor=doctor).order_by('time')[:5]

#     # All appointments
#     appointments = Appointment.objects.filter(doctor=doctor).order_by('-date', '-time')

#     context = {
#         'doctor': doctor,
#         'pet_owners': pet_owners,
#         'todays_appointments': todays_appointments,
#         'appointments': appointments,
#     }
#     return render(request, 'doctor/dashboard.html', context)

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.models import User
from pet_owner.models import Pet, MedicalReport  # ✅ Import Models
from .models import Appointment


@login_required
def doctor_dashboard(request):
    doctor = request.user

    # pets = Pet.objects.filter(owner__head=doctor).prefetch_related('reports') 
    pets=Pet.objects.filter(owner__head=doctor).values('id','name')


    pet_owners = User.objects.filter(role='pet_owner', head=doctor)
    # todays_appointments = Appointment.objects.filter(doctor=doctor).order_by('time')[:5]
    todays_appointments = Appointment.objects.filter(
    doctor=doctor,
    status="Pending"        # ✅ only show upcoming ones
).order_by('time')

    appointments = Appointment.objects.filter(doctor=doctor).order_by('-date', '-time')

    return render(request, 'doctor/dashboard.html', {
        'doctor': doctor,
        'pet_owners': pet_owners,
        'todays_appointments': todays_appointments,
        'appointments': appointments,
        'pets': pets,   # ✅ Send pets to template
    })


@login_required
def pet_reports(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, owner__head=request.user)
    reports = pet.reports.all()

    return render(request, 'doctor/pet_reports.html', {'pet': pet, 'reports': reports})


@login_required
def add_report(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, owner__head=request.user)

    if request.method == "POST":
        MedicalReport.objects.create(
            pet=pet,
            doctor=request.user,
            diagnosis=request.POST.get("diagnosis"),
            treatment=request.POST.get("treatment"),
            notes=request.POST.get("notes")
        )
        return redirect('doctor:pet_reports', pet_id=pet.id)

    return render(request, 'doctor/add_report.html', {'pet': pet})



@login_required
def appointments_view(request):
    appointments = Appointment.objects.filter(doctor=request.user).order_by('-date')
    return render(request, 'doctor/appointments.html', {'appointments': appointments})

@login_required
def complete_appointment(request, appointment_id):
    appointment = Appointment.objects.get(id=appointment_id, doctor=request.user)
    appointment.status = "Completed"
    appointment.save()
    return redirect('doctor:dashboard')