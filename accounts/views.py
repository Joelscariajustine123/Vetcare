from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

# Where each role lands after logging in
ROLE_HOME = {
    'admin': 'adminapp:home',
    'doctor': 'doctor:dashboard',
    'pet_owner': 'pet_owner:home',
}


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('Username', '').strip()
        password = request.POST.get('Password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(ROLE_HOME.get(user.role, 'accounts:login'))

        return render(request, "accounts/login.html", {"error": "Invalid credentials"})

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect('accounts:login')
