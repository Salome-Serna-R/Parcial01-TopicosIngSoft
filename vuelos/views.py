from django import forms
from django.shortcuts import redirect, render
from django.views import View

from .models import Vuelo
from django.db.models import Avg

# Create your views here.
class FormVuelo(forms.ModelForm):
    class Meta:
        model = Vuelo
        fields = ['nombre', 'tipo', 'precio']
        widgets = {
            'tipo': forms.Select(choices=Vuelo.Tipos)
        }


class RegistroVueloView(View):
    def get(self, request):
        form = FormVuelo()
        return render(request, 'register.html', {'form': form})

    def post(self, request):
        form = FormVuelo(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_vuelos')
        return render(request, 'register.html', {'form': form})

def index(request):
    return render(request, 'index.html')

def lista_vuelos(request):
    vuelos = Vuelo.objects.all().order_by('precio')
    return render(request, 'listar.html', {'vuelos': vuelos})

def vuelo_estadisticas(request):
    vuelos = Vuelo.objects.all()
    nacional_cuenta = vuelos.filter(tipo='Nacional').count()
    internacional_cuenta = vuelos.filter(tipo='Internacional').count()
    nacional_precio = vuelos.filter(tipo='Nacional').aggregate(Avg('precio'))['precio__avg'] or 0
    return render(request, 'estadisticas.html', {
        'nacional_cuenta': nacional_cuenta,
        'internacional_cuenta': internacional_cuenta,
        'nacional_precio': nacional_precio
    })

