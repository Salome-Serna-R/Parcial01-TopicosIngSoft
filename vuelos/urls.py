from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('registro/', views.RegistroVueloView.as_view(), name='registro_vuelo'),
]