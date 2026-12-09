from extensions import db
from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash


class Utilizador(UserMixin, db.Model):
    __tablename__ = "utilizadores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(254), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    lingua_preferida = db.Column(db.String(50), nullable=True)
    ativo = db.Column(db.Boolean, default=True, nullable=False)
    licoes = db.relationship("Licao", back_populates="utilizador", lazy=True)

    @property
    def is_active(self):
        return self.ativo

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Licao(db.Model):
    """Lição de um idioma (ex.: Apresentações em inglês, nível A1)."""
    __tablename__ = "licoes"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    lingua = db.Column(db.String(50), nullable=False)
    nivel = db.Column(db.String(2), nullable=False)          # A1, A2, B1, B2, C1, C2
    descricao = db.Column(db.Text, nullable=True)
    percentagem_concluida = db.Column(db.Integer, default=0, nullable=False)
    utilizador_id = db.Column(db.Integer, db.ForeignKey("utilizadores.id"), nullable=True)
    utilizador = db.relationship("Utilizador", back_populates="licoes")

    # Relação: uma Lição tem muitos Exercícios
    exercicios = db.relationship("Exercicio", backref="licao", lazy=True,
                                 cascade="all, delete-orphan",
                                 order_by="Exercicio.numero")

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "lingua": self.lingua,
            "nivel": self.nivel,
            "descricao": self.descricao,
            "percentagem_concluida": self.percentagem_concluida,
        }

    def __repr__(self):
        return f"<Licao {self.titulo}>"


class Exercicio(db.Model):
    """Exercício de uma lição."""
    __tablename__ = "exercicios"

    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.Integer, nullable=False)
    titulo = db.Column(db.String(200), nullable=False)
    enunciado = db.Column(db.Text, nullable=False)
    licao_id = db.Column(db.Integer, db.ForeignKey("licoes.id"), nullable=False)

    def __repr__(self):
        return f"<Exercicio {self.numero}: {self.titulo}>"
