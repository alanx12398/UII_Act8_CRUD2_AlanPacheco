from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='inicio'),
    path('<int:id>', views.ver_profesor, name='ver_profsesor'),
    path('agregar/', views.agregar_profesor, name='agregar_profesor'),
    path('editar/<int:id>/', views.editar_profesor, name='editar_profesor'),
    path('borrar/<int:id>/', views.borrar_profesor, name='borrar_profesor'),
]