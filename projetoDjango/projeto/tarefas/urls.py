from django.urls import path
from . import views

app_name = "tarefas"

urlpatterns = [
    path('', views.tarefas_home_view, name='home'),
    path('adicionar/', views.tarefas_adicionar_view, name='adicionar'),
    path('remover/<int:id>/', views.tarefas_remover_view, name='remover'),
    path('editar/<int:id>/', views.tarefas_editar_view, name='editar')
]
