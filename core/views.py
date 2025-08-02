from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import User


def sign_up(request):
    if request.method == "POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        double_password=request.POST.get('double_password')
        if password != double_password:
            return render(request, 'core/sign_up.html', {
                'ERROR': 'Пароли не совподают'
            })
        User.objects.create_user(
            username = username,
            email = email,
            password = password
        )
        return redirect('sign_in')
    return render(request, 'core/sign_up.html')


def sign_in(request):
    if request.method == "POST":
        email=request.POST.get('email')
        password=request.POST.get('password')
        user = authenticate(
            request, email = email, password = password
        )
        if user is not None:
            login(request, user)
        else:
            return render(request, 'core/sign_in.html', {
                'ERROR': 'Неверный логин или пароль'
            })
        return redirect('profile')
    return render(request, 'core/sign_in.html')


def sign_out(request):
    logout(request)
    return redirect('sign_in')


def profile(request):
    movies = request.user.like_movie.all()
    return render(request, 'core/profile.html', {'movies': movies})