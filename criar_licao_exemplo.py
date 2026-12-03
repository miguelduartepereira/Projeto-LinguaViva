# criar_licao_exemplo.py — cria a lição de demonstração da Sessão 6 (com 4 exercícios)
# Correr depois de "flask db upgrade":  python criar_licao_exemplo.py
from app import app
from extensions import db
from models import Licao, Exercicio

with app.app_context():
    licao = Licao(
        titulo="No restaurante — pedir uma refeição",
        lingua="Francês",
        nivel="A2",
        descricao="Aprenda a pedir uma mesa, escolher pratos do menu e pedir a conta em francês.",
        percentagem_concluida=85,
    )
    db.session.add(licao)
    db.session.commit()

    ex1 = Exercicio(numero=1, titulo="Reservar uma mesa", licao_id=licao.id,
                    enunciado="Escreva a frase para pedir uma mesa para duas pessoas às 20h.")
    ex2 = Exercicio(numero=2, titulo="Ler o menu", licao_id=licao.id,
                    enunciado="Traduza para português: entrée, plat principal, dessert e boisson.")
    ex3 = Exercicio(numero=3, titulo="Fazer o pedido", licao_id=licao.id,
                    enunciado="Peça ao empregado um prato principal e uma bebida, de forma educada.")
    ex4 = Exercicio(numero=4, titulo="Pedir a conta", licao_id=licao.id,
                    enunciado="Escreva como pede a conta e pergunta se pode pagar com cartão.")
    db.session.add_all([ex1, ex2, ex3, ex4])
    db.session.commit()

    print(f"Lição criada com id {licao.id} e 4 exercícios.")
