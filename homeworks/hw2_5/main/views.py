from django.shortcuts import redirect, render
from .forms import BookForm
from .models import Author, Book
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required


def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.author, _ = Author.objects.get_or_create(
                name=form.cleaned_data['author'].strip(),
            )
            book.save()
            return redirect('main:index')
    else:
        form = BookForm()

    return render(request, 'book_create.html', {'form': form})


def book_list(request):
    books = Book.objects.select_related('author').all()
    return render(request, 'index.html', {'books': books})


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:login')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('main:profile')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


@require_POST
def logout(request):
    auth_logout(request)
    return redirect('main:login')


@login_required(login_url='main:login')
def profile(request):
    return render(request, 'profile.html')