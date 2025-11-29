# 📋 ToDoList - Aplicação Django

Um aplicativo web simples e funcional de gerenciamento de tarefas desenvolvido com **Django**. Permite criar, editar, excluir, buscar e gerenciar o status de tarefas de forma intuitiva.

## ✨ Funcionalidades

- ✅ **CRUD Completo**: Criar, visualizar, editar e excluir tarefas
- 🔄 **Alternar Status**: Marcar tarefas como pendentes ou concluídas
- 🔍 **Busca**: Pesquisar tarefas por título ou descrição
- 🎯 **Filtros**: Filtrar tarefas por status (pendente/concluída)
- 📅 **Rastreamento de Datas**: Registro automático de data de criação e atualização
- 💬 **Mensagens de Feedback**: Notificações de sucesso para todas as operações
- 🎨 **Interface Responsiva**: Interface web amigável e moderna

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Django 4.2.7**: Framework web de alto nível
- **SQLite3**: Banco de dados relacional (incluso no Python)
- **python-decouple 3.8**: Gerenciamento de variáveis de ambiente

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)
- Git (opcional, para clonar o repositório)

## 🚀 Instalação e Configuração

### Opção 1: Setup Automático (Windows)

O projeto inclui scripts de configuração automática para Windows:

1. **Execute o script de setup:**
   ```bash
   setup.bat
   ```

   Este script irá:
   - Criar um ambiente virtual (`venv`)
   - Instalar todas as dependências
   - Criar e configurar o banco de dados

2. **Inicie o servidor:**
   ```bash
   run.bat
   ```
   
   Ou manualmente:
   ```bash
   venv\Scripts\activate
   python manage.py runserver
   ```

### Opção 2: Instalação Manual

1. **Clone ou baixe o repositório:**
   ```bash
   git clone <url-do-repositório>
   cd ToDoList-PythonFlask
   ```

2. **Crie um ambiente virtual:**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual:**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

4. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Crie as migrações do banco de dados:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```

7. **Acesse a aplicação:**
   Abra seu navegador e acesse: `http://127.0.0.1:8000/`

## 📖 Como Usar

### Página Principal

Na página inicial, você pode:

- **Visualizar todas as tarefas** listadas por ordem de criação (mais recentes primeiro)
- **Filtrar por status**: Use o filtro para exibir apenas tarefas pendentes ou concluídas
- **Buscar tarefas**: Digite no campo de busca para pesquisar por título ou descrição
- **Alternar status**: Clique no botão de toggle para marcar uma tarefa como concluída ou pendente

### Criar Nova Tarefa

1. Clique no botão **"Nova Tarefa"**
2. Preencha o formulário:
   - **Título** (obrigatório): Nome da tarefa
   - **Descrição** (opcional): Detalhes adicionais sobre a tarefa
   - **Status**: Selecione se a tarefa está pendente ou concluída
3. Clique em **"Salvar"**

### Editar Tarefa

1. Clique no botão **"Editar"** na tarefa desejada
2. Modifique os campos necessários
3. Clique em **"Salvar"**

### Excluir Tarefa

1. Clique no botão **"Excluir"** na tarefa desejada
2. Confirme a exclusão na página de confirmação

### Alternar Status Rápido

- Na página principal, clique no botão de toggle para alternar rapidamente entre pendente e concluída

## 📁 Estrutura do Projeto

```
ToDoList-PythonFlask/
│
├── manage.py                 # Script de gerenciamento do Django
├── requirements.txt          # Dependências do projeto
├── setup.bat                # Script de configuração (Windows)
├── run.bat                  # Script para iniciar servidor (Windows)
├── db.sqlite3               # Banco de dados SQLite
│
├── todo_project/            # Configurações do projeto Django
│   ├── __init__.py
│   ├── settings.py          # Configurações da aplicação
│   ├── urls.py              # URLs principais
│   ├── wsgi.py              # Configuração WSGI
│   └── asgi.py              # Configuração ASGI
│
└── tarefas/                 # Aplicação de tarefas
    ├── __init__.py
    ├── models.py            # Modelo de dados Tarefa
    ├── views.py             # Lógica de negócio (views)
    ├── forms.py             # Formulários Django
    ├── urls.py              # URLs da aplicação
    ├── admin.py             # Configuração do admin Django
    │
    ├── migrations/          # Migrações do banco de dados
    │   └── __init__.py
    │
    └── templates/           # Templates HTML
        └── tarefas/
            ├── base.html    # Template base
            ├── index.html   # Listagem de tarefas
            ├── create.html  # Criar tarefa
            ├── edit.html    # Editar tarefa
            └── delete.html  # Confirmar exclusão
```

## 🔗 URLs Disponíveis

| URL | Descrição | Método |
|-----|-----------|--------|
| `/` | Lista todas as tarefas com filtros e busca | GET |
| `/criar/` | Formulário para criar nova tarefa | GET, POST |
| `/editar/<id>/` | Formulário para editar tarefa existente | GET, POST |
| `/excluir/<id>/` | Página de confirmação e exclusão de tarefa | GET, POST |
| `/toggle/<id>/` | Alterna o status da tarefa | GET |
| `/admin/` | Painel administrativo do Django | GET |

## 🗄️ Modelo de Dados

### Tarefa (Task)

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | Integer | Chave primária (auto-incremento) |
| `titulo` | CharField(200) | Título da tarefa (obrigatório) |
| `descricao` | TextField | Descrição detalhada (opcional) |
| `status` | CharField(10) | Status: 'pendente' ou 'concluida' |
| `data_criacao` | DateTimeField | Data/hora de criação (automático) |
| `data_atualizacao` | DateTimeField | Data/hora da última atualização (automático) |

### Métodos do Modelo

- `toggle_status()`: Alterna o status entre pendente e concluída

## 🔧 Configurações Importantes

O projeto está configurado com:

- **Idioma**: Português do Brasil (`pt-br`)
- **Fuso Horário**: America/Sao_Paulo
- **Banco de Dados**: SQLite3 (desenvolvimento)
- **Debug**: Ativado (desative em produção!)

### ⚠️ Importante para Produção

Antes de fazer deploy em produção:

1. Altere `DEBUG = False` em `todo_project/settings.py`
2. Configure uma nova `SECRET_KEY`
3. Defina `ALLOWED_HOSTS` com seus domínios
4. Configure um banco de dados mais robusto (PostgreSQL, MySQL, etc.)
5. Configure arquivos estáticos e mídia
6. Use variáveis de ambiente para configurações sensíveis

## 👤 Painel Administrativo

O Django Admin está disponível em `/admin/`. Para acessar:

1. **Crie um superusuário:**
   ```bash
   python manage.py createsuperuser
   ```

2. **Acesse o painel:**
   ```
   http://127.0.0.1:8000/admin/
   ```

## 🧪 Executando Testes

Para executar os testes do projeto (se existirem):

```bash
python manage.py test
```

## 📝 Licença

Este projeto está sob a licença especificada no arquivo `LICENSE`.

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer um fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona alguma feature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abrir um Pull Request

## 📞 Suporte

Se tiver dúvidas ou encontrar problemas:

1. Verifique se seguiu todos os passos de instalação
2. Confirme que todas as dependências foram instaladas corretamente
3. Verifique os logs de erro do Django

## 🎯 Melhorias Futuras

ideias de Melhoria:

- [ ] Autenticação de usuários
- [ ] Tarefas por usuário (multi-usuário)
- [ ] Categorias/tags para tarefas
- [ ] Data de vencimento para tarefas
- [ ] Prioridades (alta, média, baixa)
- [ ] Notificações/lembretes
- [ ] 
- [ ] Interface mobile responsiva
- [ ] Exportação de tarefas (CSV, PDF)
- [ ] Modo escuro/claro

---


