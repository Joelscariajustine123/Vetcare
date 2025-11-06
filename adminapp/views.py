from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.forms import CustomUserChangeForm
from accounts.models import User

@login_required
def Home(request):
    # Doctors under this admin
    doctors = User.objects.filter(role='doctor', head=request.user)

    # Pet owners under those doctors
    pet_owners = User.objects.filter(role='pet_owner', head__in=doctors)

    # Medical stores under those doctors
    medical_stores = User.objects.filter(role='medical', head__in=doctors)

    context = {
        'users': list(doctors) + list(pet_owners) + list(medical_stores),
        'total_doctors': doctors.count(),
        'total_pet_owners': pet_owners.count(),
        'total_medical_stores': medical_stores.count(),
        'total_pets_registered': 0,
        'doctors':doctors,
        'medical_stores':medical_stores,
        'pet_owners':pet_owners
    }
    return render(request, 'admin/dashboard.html', context)


@login_required
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    form = CustomUserChangeForm(request.POST or None, instance=user)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('adminapp:home')

    return render(request, 'admin/edit_user.html', {'form': form, 'user_obj': user})

@login_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('adminapp:home')

@login_required
def add_doctor(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Create new doctor under this admin
        doctor = User.objects.create(
            username=username,
            email=email,
            role='doctor',
            head=request.user   # ✅ Assign logged-in admin as head
        )
        doctor.set_password(password)
        doctor.save()

        return redirect('adminapp:home')

    return redirect('adminapp:home')
