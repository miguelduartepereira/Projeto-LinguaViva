# criar_utilizadores.py
# Cria as contas de acesso (uma por perfil) com password guardada em bcrypt.
# Correr uma vez: python criar_utilizadores.py

import sys
from getpass import getpass

sys.path.append(".")
sys.path.append("src")

from db.connection import inicializar_bd
from services.auth_service import AuthService, PERFIS_VALIDOS
from services.professor_service import ProfessorService

inicializar_bd()
auth = AuthService()

print("=== Criar utilizadores do LinguaViva ===")
print("Perfis:", ", ".join(PERFIS_VALIDOS))

while True:
    login = input("\nUtilizador (Enter para terminar): ").strip()
    if login == "":
        break
    perfil = input("Perfil: ").strip()
    senha = getpass("Password (mín. 8 caracteres): ")   # não aparece no ecrã
    if senha != getpass("Repetir password: "):
        print("As passwords não são iguais.")
        continue
    professor = None
    if perfil == "Professor":
        # a conta de professor fica ligada ao professor (é assim que o menu sabe quem é)
        for p in ProfessorService().listar():
            print(f"  {p._id}. {p._nome}")
        escolha = input("Id do professor desta conta: ").strip()
        professor = ProfessorService().obter(int(escolha)) if escolha.isdigit() else None
        if professor is None:
            print("Professor inválido.")
            continue
    try:
        novo_id = auth.registar_utilizador(login, senha, perfil, professor)
        print("OK utilizador criado com id", novo_id)
    except ValueError as erro:
        print("Erro:", erro)
