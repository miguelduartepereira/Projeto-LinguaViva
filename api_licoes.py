# api_licoes.py — API REST do recurso "licoes"
# Rui Gonçalves - Grupo 4 LinguaViva
from flask import Blueprint, jsonify, request
from extensions import db
from models import Licao

licoes_api = Blueprint("licoes_api", __name__, url_prefix="/api/licoes")

CAMPOS_OBRIGATORIOS = ["titulo", "lingua", "nivel"]
NIVEIS = ["A1", "A2", "B1", "B2", "C1", "C2"]


# GET /api/licoes -> listar todas as lições
@licoes_api.route("", methods=["GET"])
def listar():
    items = Licao.query.all()
    return jsonify([i.to_dict() for i in items]), 200


# GET /api/licoes/<id> -> obter uma lição pelo id
@licoes_api.route("/<int:id>", methods=["GET"])
def detalhe(id):
    item = Licao.query.get_or_404(id)
    return jsonify(item.to_dict()), 200


# POST /api/licoes -> criar uma lição
@licoes_api.route("", methods=["POST"])
def criar():
    # silent=True: se o corpo não for JSON devolve None (e respondemos com o nosso erro 400)
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "JSON inválido"}), 400

    # validar campos obrigatórios
    for campo in CAMPOS_OBRIGATORIOS:
        if not dados.get(campo):
            return jsonify({"erro": f"Campo '{campo}' obrigatório"}), 422
    if dados["nivel"] not in NIVEIS:
        return jsonify({"erro": "Nível inválido (A1, A2, B1, B2, C1 ou C2)"}), 422

    item = Licao(
        titulo=dados["titulo"],
        lingua=dados["lingua"],
        nivel=dados["nivel"],
        descricao=dados.get("descricao"),
    )
    db.session.add(item)
    db.session.commit()
    return jsonify(item.to_dict()), 201


# PUT /api/licoes/<id> -> actualizar uma lição
@licoes_api.route("/<int:id>", methods=["PUT"])
def actualizar(id):
    item = Licao.query.get_or_404(id)
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "JSON inválido"}), 400

    # os campos obrigatórios não podem ficar vazios
    for campo in CAMPOS_OBRIGATORIOS:
        if campo in dados and not dados[campo]:
            return jsonify({"erro": f"Campo '{campo}' não pode ficar vazio"}), 422
    if "nivel" in dados and dados["nivel"] not in NIVEIS:
        return jsonify({"erro": "Nível inválido (A1, A2, B1, B2, C1 ou C2)"}), 422
    if "percentagem_concluida" in dados:
        p = dados["percentagem_concluida"]
        if not isinstance(p, int) or p < 0 or p > 100:
            return jsonify({"erro": "percentagem_concluida tem de ser um número de 0 a 100"}), 422

    # só muda os campos que vierem no JSON (os outros ficam como estavam)
    item.titulo = dados.get("titulo", item.titulo)
    item.lingua = dados.get("lingua", item.lingua)
    item.nivel = dados.get("nivel", item.nivel)
    item.descricao = dados.get("descricao", item.descricao)
    item.percentagem_concluida = dados.get("percentagem_concluida", item.percentagem_concluida)
    db.session.commit()
    return jsonify(item.to_dict()), 200


# DELETE /api/licoes/<id> -> apagar uma lição (204 = sem conteúdo)
@licoes_api.route("/<int:id>", methods=["DELETE"])
def apagar(id):
    item = Licao.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return "", 204
