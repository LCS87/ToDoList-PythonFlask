from django import forms
from .models import Tarefa


class TarefaForm(forms.ModelForm):
    """Formulário para criar e editar tarefas"""
    
    class Meta:
        model = Tarefa
        fields = ['titulo', 'descricao', 'status']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Digite o título da tarefa'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Digite a descrição da tarefa (opcional)'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }, choices=Tarefa.STATUS_CHOICES),
        }
        labels = {
            'titulo': 'Título',
            'descricao': 'Descrição',
            'status': 'Status',
        }

