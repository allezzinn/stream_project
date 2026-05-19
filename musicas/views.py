from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'musicas/home.html')

def lista(request):
    return render(request, 'musicas/lista.html')

def detalhe(request):
    return render(request, 'musicas/detalhe.html')