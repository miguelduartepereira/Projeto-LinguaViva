# LinguaViva — Grupo 4

Repositório do Grupo 4 (Miguel Pereira, Rui Gonçalves, Sarine Silva) · IEFP 2026.

| Pasta | Versão | UFCD |
|---|---|---|
| raiz (`app.py`, `templates/`, ...) | **Plataforma web de aprendizagem de idiomas** (Flask) | 10789 — Frameworks Web com Python |
| [`desktop/`](desktop/) | Sistema de gestão do centro de línguas (Tkinter + SQLite) | 10790 / 10795 |

---

## Versão web (Flask)

Lições de idiomas com exercícios, por nível (A1 a C2).

### Correr localmente

```
python -m venv venv
venv\Scripts\activate          (Windows)
pip install -r requirements.txt
copy .env.example .env         (e mudar a SECRET_KEY)
flask db upgrade               (cria a base de dados)
flask run
```

Abrir http://localhost:5000

### Autenticação

A aplicação inclui registo, login e logout com Flask-Login. Crie uma conta em
`/registo`; as passwords são guardadas com hash seguro. As páginas de lições
requerem sessão autenticada.

### Criar uma lição de exemplo (para a demonstração)

Opção rápida (cria a lição "No restaurante" com 4 exercícios, usada na demonstração da Sessão 6):

```
python criar_licao_exemplo.py
```

(Correr só uma vez: se correr de novo, cria outra lição igual.)

Ou, à mão, com o `flask shell`:

```
flask shell
>>> from app import db
>>> from models import Licao, Exercicio
>>> l = Licao(titulo="Apresentações em inglês", lingua="Inglês", nivel="A1",
...           descricao="Pratique como se apresentar e falar sobre informações pessoais.",
...           percentagem_concluida=67)
>>> l.exercicios = [Exercicio(numero=1, titulo="Cumprimentos", enunciado="Escreva como cumprimentaria alguém de manhã, à tarde e à noite."),
...                 Exercicio(numero=2, titulo="Apresentação pessoal", enunciado="Apresente-se: nome, idade, de onde é e o que faz."),
...                 Exercicio(numero=3, titulo="Perguntas simples", enunciado="Escreva três perguntas para conhecer uma pessoa nova.")]
>>> db.session.add(l)
>>> db.session.commit()
```

### API REST das lições (`/api/licoes`)

| Método | Endpoint | Descrição | Respostas |
|---|---|---|---|
| GET | `/api/licoes` | Lista todas as lições | 200 |
| GET | `/api/licoes/<id>` | Devolve uma lição | 200, 404 |
| POST | `/api/licoes` | Cria uma lição (`titulo`, `lingua`, `nivel` obrigatórios) | 201, 400, 422 |
| PUT | `/api/licoes/<id>` | Actualiza uma lição | 200, 404, 422 |
| DELETE | `/api/licoes/<id>` | Apaga uma lição | 204, 404 |

Exemplo (PowerShell, com a aplicação a correr):

```powershell
curl.exe -X POST http://127.0.0.1:5000/api/licoes -H "Content-Type: application/json" -d '{\"titulo\": \"No restaurante\", \"lingua\": \"Francês\", \"nivel\": \"A2\"}'
curl.exe http://127.0.0.1:5000/api/licoes
```

### Estrutura

- `app.py` — aplicação Flask e rotas HTML
- `extensions.py` — `db` e `migrate`
- `models.py` — modelos `Licao` e `Exercicio` (SQLAlchemy)
- `templates/` — `base.html` e páginas das lições
- `migrations/` — migrações do Flask-Migrate

---

## Versão desktop (Tkinter)

Ver [`desktop/README.md`](desktop/README.md). Para correr: `cd desktop` e depois `pip install -r requirements.txt` e `python main.py`.
