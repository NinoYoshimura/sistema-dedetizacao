from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)

app.secret_key = "segredo"

# BANCO
def criar_banco():

    conexao = sqlite3.connect("agendamentos.db")
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS agendamentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        data TEXT,
        horario TEXT,
        servico TEXT
    )
    """)

    conexao.commit()
    conexao.close()

criar_banco()

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        senha = request.form["senha"]

        if usuario == "ninoadm" and senha == "070326":

            session["usuario"] = usuario

            return redirect("/")

        else:

            erro = "Usuário ou senha incorretos"

            return render_template(
                "login.html",
                erro=erro
            )

    return render_template("login.html")

# LOGOUT
@app.route("/logout")
def logout():

    session.pop("usuario", None)

    return redirect("/login")

# PÁGINA PRINCIPAL
@app.route("/", methods=["GET", "POST"])
def index():

    if "usuario" not in session:
        return redirect("/login")

    if request.method == "POST":

        nome = request.form["nome"]
        data = request.form["data"]
        horario = request.form["horario"]
        servico = request.form["servico"]

        conexao = sqlite3.connect("agendamentos.db")
        cursor = conexao.cursor()

        cursor.execute("""
        INSERT INTO agendamentos
        (nome, data, horario, servico)

        VALUES (?, ?, ?, ?)
        """, (nome, data, horario, servico))

        conexao.commit()
        conexao.close()

        return redirect("/")

    conexao = sqlite3.connect("agendamentos.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM agendamentos")

    agendamentos = cursor.fetchall()

    conexao.close()

    return render_template(
        "index.html",
        agendamentos=agendamentos
    )

# EXCLUIR
@app.route("/excluir/<int:id>")
def excluir(id):

    if "usuario" not in session:
        return redirect("/login")

    conexao = sqlite3.connect("agendamentos.db")
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM agendamentos WHERE id = ?",
        (id,)
    )

    conexao.commit()
    conexao.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)