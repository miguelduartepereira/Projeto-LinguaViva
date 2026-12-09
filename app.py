import os
from urllib.parse import urljoin, urlparse
from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
from flask_login import LoginManager, current_user, login_required, login_user, logout_user
from sqlalchemy import or_
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-nao-usar-em-prod")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///linguaviva.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Inicializar extensões
from extensions import db, migrate
db.init_app(app)
migrate.init_app(app, db)
login_manager = LoginManager(app)
login_manager.login_view = "auth_login"
login_manager.login_message = "Por favor, inicie sessão para aceder a esta página."
login_manager.login_message_category = "error"

# Importar os modelos depois de configurar o db (o Flask-Migrate precisa de os conhecer)
from models import Licao, Exercicio, Utilizador

# Registar o Blueprint da API das lições
from api_licoes import licoes_api
app.register_blueprint(licoes_api)

NIVEIS = ["A1", "A2", "B1", "B2", "C1", "C2"]


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Utilizador, int(user_id))


def url_seguro(destino):
    if not destino:
        return False
    base = urlparse(request.host_url)
    alvo = urlparse(urljoin(request.host_url, destino))
    return alvo.scheme in ("http", "https") and alvo.netloc == base.netloc


# ── Formulários ───────────────────────────────────────────────────────────────
class LicaoForm(FlaskForm):
    titulo = StringField("Título", validators=[DataRequired(), Length(max=200)])
    lingua = StringField("Língua", validators=[DataRequired(), Length(max=50)])
    nivel = SelectField("Nível", choices=NIVEIS)
    descricao = TextAreaField("Descrição")
    submit = SubmitField("Guardar")


# ── Lições (HTML) ──────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return redirect(url_for("licoes_lista"))


@app.route("/registo", methods=["GET", "POST"])
def auth_registo():
    if current_user.is_authenticated:
        return redirect(url_for("licoes_lista"))
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        lingua_preferida = request.form.get("lingua_preferida", "").strip() or None
        if not nome or not email or not password:
            flash("Preencha todos os campos obrigatórios.", "error")
        elif "@" not in email:
            flash("Introduza um email válido.", "error")
        elif len(password) < 8:
            flash("A password deve ter pelo menos 8 caracteres.", "error")
        elif Utilizador.query.filter(db.func.lower(Utilizador.email) == email).first():
            flash("Email já registado.", "error")
        else:
            utilizador = Utilizador(
                nome=nome, email=email, lingua_preferida=lingua_preferida
            )
            utilizador.set_password(password)
            db.session.add(utilizador)
            db.session.commit()
            login_user(utilizador)
            flash("Conta criada com sucesso.", "success")
            return redirect(url_for("licoes_lista"))
    return render_template("auth/registo.html")


@app.route("/login", methods=["GET", "POST"])
def auth_login():
    if current_user.is_authenticated:
        return redirect(url_for("licoes_lista"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        utilizador = Utilizador.query.filter(
            db.func.lower(Utilizador.email) == email
        ).first()
        if utilizador and utilizador.ativo and utilizador.check_password(password):
            login_user(utilizador, remember=request.form.get("lembrar") == "on")
            destino = request.args.get("next")
            return redirect(destino if url_seguro(destino) else url_for("licoes_lista"))
        flash("Email ou password incorretos.", "error")
    return render_template("auth/login.html")


@app.route("/logout")
@login_required
def auth_logout():
    logout_user()
    flash("Sessão terminada.", "success")
    return redirect(url_for("auth_login"))


@app.route("/licoes")
@login_required
def licoes_lista():
    licoes = Licao.query.filter(
        or_(Licao.utilizador_id.is_(None), Licao.utilizador_id == current_user.id)
    ).order_by(Licao.lingua, Licao.nivel).all()
    return render_template("licoes/lista.html", licoes=licoes)


@app.route("/licoes/<int:id>")
@login_required
def licao_detalhe(id):
    licao = Licao.query.get_or_404(id)
    if licao.utilizador_id is not None and licao.utilizador_id != current_user.id:
        return render_template("404.html"), 404
    return render_template("licoes/detalhe.html", licao=licao)


@app.route("/licoes/nova", methods=["GET", "POST"])
@login_required
def licao_nova():
    form = LicaoForm()
    if form.validate_on_submit():
        licao = Licao(titulo=form.titulo.data, lingua=form.lingua.data,
                      nivel=form.nivel.data, descricao=form.descricao.data,
                      utilizador=current_user)
        db.session.add(licao)
        db.session.commit()
        flash("Lição criada!", "success")
        return redirect(url_for("licao_detalhe", id=licao.id))   # padrão PRG
    return render_template("licoes/nova.html", form=form)


# ── Erros ─────────────────────────────────────────────────────────────────────
@app.errorhandler(404)
def erro_404(e):
    if request.path.startswith("/api/"):          # a API responde sempre em JSON
        return jsonify({"erro": "Recurso não encontrado"}), 404
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG", "0") == "1")
