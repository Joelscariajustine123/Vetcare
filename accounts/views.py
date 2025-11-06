from django.shortcuts import render, redirect # type: ignore
from django.contrib.auth import authenticate, login, logout # type: ignore

from django.shortcuts import render, redirect # type: ignore
from django.contrib.auth import authenticate, login # type: ignore
from .models import User

def login_view(request):
    if request.method == "POST":
        username = request.POST['Username']
        password = request.POST['Password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect based on role
            if user.role == 'admin':
                return redirect('adminapp:home')  
            elif user.role == 'doctor':
                return redirect('doctor:dashboard')  
            elif user.role == 'pet_owner':
                return redirect('pet_owner:home') 
            else:
                return redirect('accounts:login') 

        else:
            return render(request, "accounts/login.html", {"error": "Invalid credentials"})

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect('accounts:login')
 