from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def admin_login(request):
    if request.user.is_authenticated:
        return redirect('employee_list')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('employee_list')
        else:
            messages.error(request, 'Username atau password salah')

    return render(request, 'login.html')


def admin_logout(request):
    logout(request)
    return redirect('login')
