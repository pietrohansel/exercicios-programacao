from flask import Flask, render_template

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
    return f"<h1>Perfil aluno</h1><p>{nome.capitalize()}</p>"


@app.route("/curso/<int:id_curso>")
def detalhes_curso(id_curso):
    return f"<h1>Detalhes do curso: {id_curso}</h1>"


if __name__ == "__main__":
    app.run(debug=True)
