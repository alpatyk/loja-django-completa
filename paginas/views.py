from django.shortcuts import render

def home(request):
    return render(request, 'paginas/home.html')

def sobre(request):
    return render(request, 'paginas/sobre.html')