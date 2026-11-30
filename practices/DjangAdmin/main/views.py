from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import Enrollment

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:login')
    else:
        form = UserCreationForm()

    return render(request, 'main/signup.html', {'form': form})


def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('main:profile')
    else:
        form = AuthenticationForm()

    return render(request, 'main/login.html', {'form': form})


@require_POST
def logout(request):
    auth_logout(request)
    return redirect('main:login')


@login_required(login_url='main:login')
def profile(request):
    enrollments = Enrollment.objects.filter(user=request.user).select_related('event')
    return render(request, 'main/profile.html', {'user': request.user, 'enrollments': enrollments})