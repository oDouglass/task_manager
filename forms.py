from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Length

class RegisterForm(FlaskForm):
    username = StringField("Usuário", validators=[DataRequired(), Length(min=3, max=50)])
    password = PasswordField("Senha", validators=[DataRequired(), Length(min=4)])
    submit = SubmitField("Registrar")

class LoginForm(FlaskForm):
    username = StringField("Usuário", validators=[DataRequired()])
    password = PasswordField("Senha", validators=[DataRequired()])
    submit = SubmitField("Login")

class TaskForm(FlaskForm):
    title = StringField("Título", validators=[DataRequired()])
    description = TextAreaField("Descrição")
    status = SelectField("Status", choices=[
        ("pendente", "Pendente"),
        ("em andamento", "Em andamento"),
        ("concluída", "Concluída")
    ])
    assigned_to = SelectField("Atribuir a", coerce=int, choices=[], default=0)
    submit = SubmitField("Salvar")
