import os

from flask import Flask, render_template
from markupsafe import escape

app = Flask(__name__)

# @app.route("/")
# def home():
#     return "<h1>Olá, Mundo<h1>"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/perfil")
def perfil():
    nome_usuario = "Pietro"
    curso_atual = "SQL"
    return render_template("perfil.html", nome = nome_usuario, curso = curso_atual)

@app.route("/sobre")
def sobre():
    return "<h1>Sobre nós</h1>"


@app.route("/aluno/<nome>")
def perfil_aluno(nome):
    # O nome vem da URL: escape() impede refletir HTML/JS enviado por terceiros.
    return f"<h1>Perfil aluno</h1><p>{escape(nome.capitalize())}</p>"


@app.route("/curso/<int:id_curso>")
def detalhes_curso(id_curso):
    # <int:...> ja garante um inteiro; int() deixa isso explicito.
    return f"<h1>Detalhes do curso: {int(id_curso)}</h1>"


if __name__ == "__main__":
    # O modo debug liga o depurador do Werkzeug, que permite executar codigo
    # pelo navegador. So habilite em ambiente local com FLASK_DEBUG=1.
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
