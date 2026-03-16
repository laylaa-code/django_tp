from django.shortcuts import render, redirect
from .models import Feature
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def index(request):

    features = Feature.objects.all()

    return render(request, 'index.html', {'features': features})


def counter(request):

    text = request.POST['text']

    words = text.split()

    count = len(words)

    return render(request, 'counter.html', {'count': count})


def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists")
            return redirect('register')

        else:

            user = User.objects.create_user(username=username, password=password)
            user.save()

            messages.success(request, "User created successfully")
            return redirect('login')

    return render(request, 'register.html')


def login_user(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user is not None:

            login(request, user)
            return redirect('index')

        else:

            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')


def logout_user(request):

    logout(request)

    return redirect('index')