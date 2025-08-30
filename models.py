from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    # relacionamento: apenas as tarefas criadas pelo usuário
    tasks = db.relationship(
        "Task",
        backref="owner",
        lazy=True,
        foreign_keys="Task.user_id"
    )
    # relacionamento: tarefas atribuídas a este usuário
    assigned_tasks = db.relationship(
        "Task",
        backref="assigned_user",
        lazy=True,
        foreign_keys="Task.assigned_to"
    )

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default="pendente")  # pendente, em andamento, concluída

    # dono da tarefa, quem criou
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    # atribuído a outro usuário *opcional*
    assigned_to = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
