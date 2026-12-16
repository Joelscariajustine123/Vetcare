from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from accounts.decorators import role_required
from accounts.forms import CustomUserChangeForm
from accounts.models import User


def _managed_users(admin):
    """Users in this admin's tree: their doctors, and the pet owners / medical stores under those doctors."""
    return User.objects.filter(Q(head=admin) | Q(head__head=admin))


@role_required('admin')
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
        'doctors': doctors,
        'medical_stores': medical_stores,
        'pet_owners': pet_owners,
    }
    return render(request, 'admin/dashboard.html', context)


@role_required('admin')
def edit_user(request, user_id):
    user = get_object_or_404(_managed_users(request.user), id=user_id)

    form = CustomUserChangeForm(request.POST or None, instance=user)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('adminapp:home')

    return render(request, 'admin/edit_user.html', {'form': form, 'user_obj': user})


@role_required('admin')
def delete_user(request, user_id):
    user = get_object_or_404(_managed_users(request.user), id=user_id)
    user.delete()
    return redirect('adminapp:home')


@role_required('admin')
def add_doctor(request):
    if request.method == "POST":
        username = (request.POST.get('username') or '').strip()
        email = (request.POST.get('email') or '').strip()
        password = request.POST.get('password') or ''

        # Skip invalid input instead of crashing on a duplicate username or empty password
        if username and password and not User.objects.filter(username=username).exists():
            # Create new doctor under this admin; create_user hashes the password
            User.objects.create_user(
                username=username,
                email=email,
                password=password,
                role='doctor',
                head=request.user,  # assign logged-in admin as head
            )

    return redirect('adminapp:home')
