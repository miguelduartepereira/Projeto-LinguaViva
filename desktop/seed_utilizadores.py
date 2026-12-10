# seed_utilizadores.py
# Cria 3 utilizadores de teste, 1 de cada perfil (Secretaria, Professor, Direcao).
# A password vem do ficheiro .env (LINGUAVIVA_SENHA_TESTE), não fica escrita no código.
# Correr uma vez, na pasta desktop:  python seed_utilizadores.py
# Rui Gonçalves - Grupo 4

import os
import sys

sys.path.append(".")
sys.path.append("src")

from db.connection import inicializar_bd
from models.professor import Professor
from repositories.utilizador_repository import UtilizadorRepository
from services.auth_service import AuthService          # ao importar, lê o .env
from services.professor_service import ProfessorService

senha = os.environ.get("LINGUAVIVA_SENHA_TESTE")
if not senha:
    print("Falta a LINGUAVIVA_SENHA_TESTE no .env (ver .env.example).")
    sys.exit(1)

inicializar_bd()
auth = AuthService()
professores = ProfessorService()

# a conta de professor tem de estar ligada a um professor (é assim que o menu sabe quem é)
ativos = [p for p in professores.listar() if p._ativo]
if ativos:
    professor = ativos[0]
else:
    novo_id = professores.registar(Professor(0, "Professor de Teste", "910000000",
                                             "professor@linguaviva.pt", 15.0, True))
    professor = professores.obter(novo_id)

utilizadores = [
    ("secretaria", "Secretaria", None),
    ("professor", "Professor", professor),
    ("direcao", "Direcao", None),
]

for login, perfil, prof in utilizadores:
    if UtilizadorRepository().obter_por_username(login) is not None:
        print("Já existe:", login)
        continue
    auth.registar_utilizador(login, senha, perfil, prof)
    print("Criado:", login, "(" + perfil + ")")

print("Feito. Entrar com estes utilizadores e a password do .env.")
