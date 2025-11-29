@echo off
echo ====================================
echo   Configuracao do Projeto To-Do List
echo ====================================
echo.

echo [1/4] Criando ambiente virtual...
python -m venv venv
if errorlevel 1 (
    echo ERRO: Falha ao criar ambiente virtual
    pause
    exit /b 1
)

echo [2/4] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo [3/4] Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERRO: Falha ao instalar dependencias
    pause
    exit /b 1
)

echo [4/4] Criando banco de dados...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo ERRO: Falha ao criar banco de dados
    pause
    exit /b 1
)

echo.
echo ====================================
echo   Configuracao concluida!
echo ====================================
echo.
echo Para iniciar o servidor, execute:
echo   python manage.py runserver
echo.
echo Para criar um superusuario (opcional):
echo   python manage.py createsuperuser
echo.
pause

