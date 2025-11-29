from django.db import models
from django.utils import timezone


class Tarefa(models.Model):
    """Modelo para representar uma tarefa"""
    
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('concluida', 'Concluída'),
    ]
    
    titulo = models.CharField(max_length=200, verbose_name='Título')
    descricao = models.TextField(blank=True, null=True, verbose_name='Descrição')
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pendente',
        verbose_name='Status'
    )
    data_criacao = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Data de Criação'
    )
    data_atualizacao = models.DateTimeField(
        auto_now=True,
        verbose_name='Data de Atualização'
    )
    
    class Meta:
        verbose_name = 'Tarefa'
        verbose_name_plural = 'Tarefas'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return self.titulo
    
    def toggle_status(self):
        """Alterna o status da tarefa entre pendente e concluída"""
        if self.status == 'pendente':
            self.status = 'concluida'
        else:
            self.status = 'pendente'
        self.save()

