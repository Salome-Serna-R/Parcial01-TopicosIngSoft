from django import forms
from django.shortcuts import redirect, render
from django.views import View

from .models import Vuelo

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
