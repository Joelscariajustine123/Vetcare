from django.shortcuts import render, redirect, get_object_or_404
from accounts.decorators import role_required
from accounts.models import User
from doctor.models import Appointment
from .models import Pet, MedicalReport


@role_required('pet_owner')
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


@role_required('pet_owner')
def book_appointment(request):
    if request.method == "POST":
        date = request.POST.get('date')
        time = request.POST.get('time')
        if not (date and time):
            return redirect('pet_owner:home')

        # The pet must belong to this owner; the doctor is always the owner's own doctor
        pet = get_object_or_404(Pet, id=request.POST.get('pet'), owner=request.user)
        doctor = get_object_or_404(User, id=request.user.head_id, role='doctor')

        Appointment.objects.create(
            pet_owner=request.user,
            doctor=doctor,
            pet_name=pet.name,
            date=date,
            time=time
        )

    return redirect('pet_owner:home')


@role_required('pet_owner')
def add_pet(request):
    if request.method == "POST":
        name = (request.POST.get("name") or '').strip()
        species = (request.POST.get("species") or '').strip()
        if name and species:
            Pet.objects.create(
                owner=request.user,
                name=name,
                species=species,
                breed=request.POST.get("breed") or None,
                age=request.POST.get("age") or None,
                photo=request.FILES.get("image"),
            )
    return redirect('pet_owner:home')
