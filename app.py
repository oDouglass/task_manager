from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_required, logout_user, login_user, current_user
from config import Config
from forms import RegisterForm, LoginForm, TaskForm
from models import db, User, Task
from werkzeug.security import generate_password_hash, check_password_hash
from collections import Counter

# Inicialização do app
app = Flask(__name__)
app.config.from_object(Config)

# Inicialização DB e LoginManager
db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/")
@login_required
def dashboard():
    status_filter = request.args.get("status") # pode ser None, "pendente", "em andamento", "concluída"

    # Minhas tarefas criadas
    my_query = Task.query.filter_by(user_id=current_user.id)
    if status_filter:
        my_query = my_query.filter_by(status=status_filter)
    my_tasks = my_query.all()

    # Tarefas atribuídas a mim
    assigned_query = Task.query.filter_by(assigned_to=current_user.id)
    if status_filter:
        assigned_query = assigned_query.filter_by(status=status_filter)
    assigned_tasks = assigned_query.all()

    # Funcao para contar tarefas por status
    def contar_status(tasks):
        counts = Counter([t.status for t in tasks])
        return {
            "pendente": counts.get("pendente", 0),
            "em andamento": counts.get("em andamento", 0),
            "concluída": counts.get("concluída", 0)
        }

    # para exibir os contadores no dashboard
    my_counts = contar_status(my_tasks)
    assigned_counts = contar_status(assigned_tasks)

    return render_template(
        "dashboard.html",
        my_tasks=my_tasks,
        assigned_tasks=assigned_tasks,
        my_counts=my_counts,
        assigned_counts=assigned_counts,
        status_filter=status_filter
    )

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        existing = User.query.filter_by(username=form.username.data).first()
        if existing:
            flash("Usuário já existe!", "danger")
        else:
            hashed_pw = generate_password_hash(form.password.data)
            new_user = User(username=form.username.data, password=hashed_pw)
            db.session.add(new_user)
            db.session.commit()
            flash("Usuário registrado com sucesso!", "success")
            return redirect(url_for("login"))
    return render_template("register.html", form=form)

@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for("dashboard"))
        else:
            flash("Usuário ou senha inválidos", "danger")
    return render_template("login.html", form=form)

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

@app.route("/tasks")
@login_required
def task_list():
    status_filter = request.args.get("status")
    query = Task.query.filter_by(user_id=current_user.id)
    if status_filter:
        query = query.filter_by(status=status_filter)
    tasks = query.all()
    return render_template("tasks.html", tasks=tasks, status_filter=status_filter)

@app.route("/tasks/create", methods=["GET", "POST"])
@login_required
def task_create():
    form = TaskForm()
    form.assigned_to.choices = [(0, "Nenhum")] + [(u.id, u.username) for u in User.query.all()]
    
    if form.validate_on_submit():
        assigned_id = form.assigned_to.data if form.assigned_to.data != 0 else None
        new_task = Task(
            title=form.title.data,
            description=form.description.data,
            status=form.status.data,
            user_id=current_user.id,  # o criador
            assigned_to=assigned_id   # a quem foi atribuído
        )
        db.session.add(new_task)
        db.session.commit()
        flash("Tarefa criada com sucesso!", "success")
        return redirect(url_for("task_list"))
    return render_template("task_form.html", form=form, action="Criar")

@app.route("/tasks/edit/<int:task_id>", methods=["GET", "POST"])
@login_required
def task_edit(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        flash("Você não pode editar esta tarefa.", "danger")
        return redirect(url_for("task_list"))

    form = TaskForm()
    form.assigned_to.choices = [(0, "Nenhum")] + [(u.id, u.username) for u in User.query.all()]
    if request.method == "GET":
        form.process(obj=task)
        form.assigned_to.data = task.assigned_to or 0

    if form.validate_on_submit():
        task.title = form.title.data
        task.description = form.description.data
        task.status = form.status.data
        task.assigned_to = form.assigned_to.data if form.assigned_to.data != 0 else None
        db.session.commit()
        flash("Tarefa atualizada com sucesso!", "success")
        return redirect(url_for("task_list"))
    return render_template("task_form.html", form=form, action="Editar")

@app.route("/tasks/delete/<int:task_id>")
@login_required
def task_delete(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        flash("Você não pode excluir esta tarefa.", "danger")
        return redirect(url_for("task_list"))
    db.session.delete(task)
    db.session.commit()
    flash("Tarefa excluída com sucesso!", "success")
    return redirect(url_for("task_list"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
