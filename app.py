import os
from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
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

# Importar os modelos depois de configurar o db (o Flask-Migrate precisa de os conhecer)
from models import Licao, Exercicio

# Registar o Blueprint da API das lições
from api_licoes import licoes_api
app.register_blueprint(licoes_api)

NIVEIS = ["A1", "A2", "B1", "B2", "C1", "C2"]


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


@app.route("/licoes")
def licoes_lista():
    licoes = Licao.query.order_by(Licao.lingua, Licao.nivel).all()
    return render_template("licoes/lista.html", licoes=licoes)


@app.route("/licoes/<int:id>")
def licao_detalhe(id):
    licao = Licao.query.get_or_404(id)
    return render_template("licoes/detalhe.html", licao=licao)


@app.route("/licoes/nova", methods=["GET", "POST"])
def licao_nova():
    form = LicaoForm()
    if form.validate_on_submit():
        licao = Licao(titulo=form.titulo.data, lingua=form.lingua.data,
                      nivel=form.nivel.data, descricao=form.descricao.data)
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
