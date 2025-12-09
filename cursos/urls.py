from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('sair/', views.sair, name='sair'),
    path('curso/<int:id>', views.curso, name='curso'),
    path('aula/<int:id>', views.aula, name = 'aula'),
    path('curso/<int:curso_id>/aula/add/', views.aula_create, name='aula_add'),
    path('aula/<int:id>/edit/', views.aula_edit, name='aula_edit'),
    path('comentarios/', views.comentarios, name='comentarios'),
    path('processa_avaliacao/', views.processa_avaliacao, name='processa_avaliacao')

]
