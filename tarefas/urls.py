from django.urls import path
from . import views

app_name = 'tarefas'

urlpatterns = [
    path('', views.index, name='index'),
    path('criar/', views.criar, name='criar'),
    path('editar/<int:id>/', views.editar, name='editar'),
    path('excluir/<int:id>/', views.excluir, name='excluir'),
    path('toggle/<int:id>/', views.toggle_status, name='toggle_status'),
]

