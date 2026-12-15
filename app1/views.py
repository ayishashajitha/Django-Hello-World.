from django.shortcuts import render, redirect
from .models import Destination

def home(request):
    dest1 = Destination()
    dest1.id = 1
    dest1.name = 'Paris'
    dest1.img = 'place1.jpg'
    dest1.desc = 'City of love and lights.'
    dest1.price = 700
    dest1.offer = False

    dest2 = Destination()
    dest2.id = 2
    dest2.name = 'Venice'
    dest2.img = 'place2.jpg'
    dest2.desc = 'Beautiful canals and bridges.'
    dest2.price = 650
    dest2.offer = True

    dest3 = Destination()
    dest3.id = 3
    dest3.name = 'Maldives'
    dest3.img = 'place3.jpg'
    dest3.desc = 'Clear water and white sand.'
    dest3.price = 900
    dest3.offer = False

    dests = [dest1, dest2, dest3]

    return render(request, 'index.html', {'dests': dests})

def add(request):
    if request.method == 'POST':
        num1 = int(request.POST['num1'])
        num2 = int(request.POST['num2'])
        res = num1 + num2
        return render(request, 'result.html', {'result': res})
    return redirect('/')