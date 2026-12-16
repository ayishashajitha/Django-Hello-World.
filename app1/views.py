from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Destination

def home(request):
    dests = Destination.objects.all()
    return render(request, 'index.html', {'dests': dests})

def add(request):
    if request.method == 'POST':
        num1 = int(request.POST['num1'])
        num2 = int(request.POST['num2'])
        res = num1 + num2
        return render(request, 'result.html', {'result': res})
    return redirect('/')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            return render(request, 'register.html', {'error': 'Passwords do not match'})
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already taken'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('/')
    return render(request, 'register.html')