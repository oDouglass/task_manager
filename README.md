## Estrutura do projeto

task_manager/
│── app.py              # Arquivo principal Flask
│── config.py           # Configurações do sistema
│── models.py           # Modelos do banco de dados
│── forms.py            # Formulários com WTForms
│── requirements.txt    # Dependências do projeto
│── /templates          # Arquivos HTML
│    ├── base.html
│    ├── login.html
│    ├── register.html
│    ├── dashboard.html
│    └── tasks.html
│── /static             # Arquivos estáticos (CSS, JS, imagens)
│    └── style.css
│── /instance           # Banco SQLite (database.db)

### INSTALAÇÃO E EXECUÇÃO
## Clonar Repositório:
```bash
git clone https://github.com/.....
cd task_manager

python -m venv venv

.\venv\Scripts\activate

pip install -r requirements.txt

python app.py

O servidor iniciará em: http://127.0.0.1:5000

#Se você estiver desenvolvendo e decidir adicionar uma nova biblioteca
pip install flask-mail #exemplo..
pip freeze > requirements.txt # para atualizar o arquivo

#Nao é necessário se voce rodar o pip install -r requirements
pip install flask flask_sqlalchemy flask_login flask_wtf wtforms werkzeug
```
### USO DO SISTEMA

1.1 Cadastro e Autenticação

Acesse /register para criar um novo usuário.

Depois faça login em /login.

Ao logar, será redirecionado para o dashboard.

1.2 Gerenciamento de Tarefas

No menu superior, acesse Gerenciar Tarefas.

Crie novas tarefas, edite existentes ou exclua.

Ao criar ou editar, é possível atribuir a tarefa a outro usuário.

1.3 Dashboard

Mostra duas visões:

Tarefas criadas pelo usuário.

Tarefas atribuídas ao usuário.

Inclui filtros por status e contadores dinâmicos.
