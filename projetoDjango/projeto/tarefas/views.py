from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import TarefaForm
from .models import TarefaModel
from django.http import HttpRequest

def tarefas_home_view(request: HttpRequest):
    contexto = {
        "nome": "Samuel",
        "tarefas": TarefaModel.objects.all()
    }
    return render(request, 'tarefas/home.html', contexto)


def tarefas_adicionar_view(request: HttpRequest):

    if request.method == "POST":
        formulario = TarefaForm(request.POST)
        if formulario.is_valid():
            formulario.save() 
            return redirect("tarefas:home")

    contexto = {
        "form": TarefaForm()
    }
    return render(request, 'tarefas/adicionar.html', contexto)


def tarefas_remover_view(request:HttpRequest, id):   
    tarefa = get_object_or_404(TarefaModel, id=id)
    tarefa.delete()
    return redirect("tarefas:home")

def tarefas_editar_view(request:HttpRequest, id):
    tarefa = get_object_or_404(TarefaModel, id=id)

    if request.method == "POST":
        formulario = TarefaForm(request.POST, instance=tarefa)
        if formulario.is_valid():
            formulario.save()
            return redirect("tarefas:home")
    else:
        formulario = TarefaForm(instance=tarefa)

    contexto = {
        "form": formulario
    }
    return render(request, 'tarefas/editar.html', contexto)
