from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

def login_view(request):
    error = None
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('club')
        else:
            error = 'Неверный логин или пароль'
    else:
        form = AuthenticationForm()
        
    return render(request, 'main/login.html', {'form': form, 'error': error})

@login_required
def club_view(request):
    return render(request, 'main/club.html')

def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')
