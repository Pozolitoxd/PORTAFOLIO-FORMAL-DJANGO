from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('sobre-mi/', views.sobre_mi, name='sobre_mi'),
    path('contactame/', views.contactame, name='contactame'),
    path('proyectos/', views.proyectos_list, name='proyectos_list'),
    path('proyectos/crear/', views.proyecto_create, name='proyecto_create'),
    path('proyectos/<int:pk>/editar/', views.proyecto_edit, name='proyecto_edit'),
    path('proyectos/<int:pk>/eliminar/', views.proyecto_delete, name='proyecto_delete'),
] 