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
