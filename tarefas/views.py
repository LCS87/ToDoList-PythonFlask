from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Tarefa
from .forms import TarefaForm


def index(request):
    """Lista todas as tarefas com opção de filtro"""
    tarefas = Tarefa.objects.all()
    
    # Filtro por status
    filtro_status = request.GET.get('status', '')
    if filtro_status:
        tarefas = tarefas.filter(status=filtro_status)
    
    # Busca por título ou descrição
    busca = request.GET.get('busca', '')
    if busca:
        tarefas = tarefas.filter(
            Q(titulo__icontains=busca) | Q(descricao__icontains=busca)
        )
    
    context = {
        'tarefas': tarefas,
        'filtro_status': filtro_status,
        'busca': busca,
    }
    return render(request, 'tarefas/index.html', context)


def criar(request):
    """Cria uma nova tarefa"""
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarefa criada com sucesso!')
            return redirect('index')
    else:
        form = TarefaForm()
    
    return render(request, 'tarefas/create.html', {'form': form})


def editar(request, id):
    """Edita uma tarefa existente"""
    tarefa = get_object_or_404(Tarefa, id=id)
    
    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarefa atualizada com sucesso!')
            return redirect('index')
    else:
        form = TarefaForm(instance=tarefa)
    
    return render(request, 'tarefas/edit.html', {'form': form, 'tarefa': tarefa})


def excluir(request, id):
    """Exclui uma tarefa"""
    tarefa = get_object_or_404(Tarefa, id=id)
    
    if request.method == 'POST':
        tarefa.delete()
        messages.success(request, 'Tarefa excluída com sucesso!')
        return redirect('index')
    
    return render(request, 'tarefas/delete.html', {'tarefa': tarefa})


def toggle_status(request, id):
    """Alterna o status da tarefa (pendente/concluída)"""
    tarefa = get_object_or_404(Tarefa, id=id)
    tarefa.toggle_status()
    
    status_msg = 'concluída' if tarefa.status == 'concluida' else 'pendente'
    messages.success(request, f'Tarefa marcada como {status_msg}!')
    
    return redirect('index')

