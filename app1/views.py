from django.shortcuts import render, redirect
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