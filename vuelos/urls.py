from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('registro/', views.RegistroVueloView.as_view(), name='registro_vuelo'),
    path('lista_vuelos/', views.lista_vuelos, name='lista_vuelos'),
    path('estadisticas/', views.vuelo_estadisticas, name='estadisticas'),
]