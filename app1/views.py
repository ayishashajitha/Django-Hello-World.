from django.shortcuts import render, redirect

def home(request):
    return render(request, 'home.html', {'name': 'Ayisha'})

def add(request):
    if request.method == 'POST':
        num1 = int(request.POST['num1'])
        num2 = int(request.POST['num2'])
        res = num1 + num2
        return render(request, 'result.html', {'result': res})
    return redirect('/')