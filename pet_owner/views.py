from django.contrib.auth.decorators import login_required
from accounts.models import User
from doctor.models import Appointment 
from django.shortcuts import render, redirect
from .models import *




@login_required
def owner_dashboard(request):
    owner = request.user
    pets = Pet.objects.filter(owner=owner).prefetch_related('reports')
    reports = MedicalReport.objects.filter(pet__in=pets).order_by('-report_date')
    appointments = Appointment.objects.filter(pet_owner=owner).order_by('-date', '-time')

    doctors = User.objects.filter(role='doctor', id=owner.head_id)

    return render(request, 'pet_owner/dashboard.html', {
        'owner': owner,
        'pets': pets,
        'reports': reports,
        'appointments': appointments,
        'doctors': doctors,
    })



@login_required
def book_appointment(request):
    if request.method == "POST":
        pet_id = request.POST.get('pet')
        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time')

        pet = Pet.objects.get(id=pet_id)
        doctor = User.objects.get(id=doctor_id)

        Appointment.objects.create(
            pet_owner=request.user,
            doctor=doctor,
            pet_name=pet.name,
            date=date,
            time=time
        )

        return redirect('pet_owner:home')

    return redirect('pet_owner:home')

@login_required
def add_pet(request):
    if request.method == "POST":
        Pet.objects.create(
            owner=request.user,
            name=request.POST.get("name"),
            species=request.POST.get("species"),
            breed=request.POST.get("breed"),
            age=request.POST.get("age") or None,
            photo=request.FILES.get("image")   # ✅ CORRECT
        )
        return redirect('pet_owner:home')  # ✅ also fix redirect name
    return redirect('pet_owner:home')
