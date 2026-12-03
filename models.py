from extensions import db


class Licao(db.Model):
    """Lição de um idioma (ex.: Apresentações em inglês, nível A1)."""
    __tablename__ = "licoes"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    lingua = db.Column(db.String(50), nullable=False)
    nivel = db.Column(db.String(2), nullable=False)          # A1, A2, B1, B2, C1, C2
    descricao = db.Column(db.Text, nullable=True)
    percentagem_concluida = db.Column(db.Integer, default=0, nullable=False)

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
