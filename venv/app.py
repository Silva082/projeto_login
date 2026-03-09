from flask import Flask, render_template, request, redirect, flash, url_for
import json
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "123456"

ARQUIVO = "usuarios.json"


def carregar_usuarios():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except:
        return []


def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w") as f:
        json.dump(usuarios, f, indent=4)


# TELA PRINCIPAL
@app.route("/")
def index():
    return render_template("index.html")


# LISTAGEM
@app.route("/usuarios")
def usuarios():
    usuarios = carregar_usuarios()
    total = len(usuarios)
    return render_template("usuarios.html", usuarios=usuarios, total=total)


# CADASTRO
@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":

        nome = request.form["nome"]
        cpf = request.form["cpf"]
        email = request.form["email"]
        idade = request.form["idade"]
        senha = request.form["senha"]

        # REGRA: MAIOR DE 18
        if int(idade) < 18:
            flash("Usuário deve ser maior de idade.", "erro")
            return render_template("cadastro.html")

        usuarios = carregar_usuarios()

        senha_hash = generate_password_hash(senha)

        usuarios.append({
            "nome": nome,
            "cpf": cpf,
            "email": email,
            "idade": idade,
            "senha": senha_hash
        })

        salvar_usuarios(usuarios)

        flash("Usuário cadastrado com sucesso!", "sucesso")
        return redirect("/usuarios")

    return render_template("cadastro.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        cpf = request.form["cpf"]
        senha_digitada = request.form["senha"]

        usuarios = carregar_usuarios()

        for usuario in usuarios:

            if usuario["cpf"] == cpf and check_password_hash(usuario["senha"], senha_digitada):
                flash("Login realizado com sucesso", "sucesso")
                return redirect("/usuarios")

        flash("CPF ou senha incorretos", "erro")

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)