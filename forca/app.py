import os
import secrets
import string

from flask import Flask, redirect, render_template, request, session, url_for

from jogo import MAX_ERROS, JogoDaForca

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# A palavra fica no servidor: o cookie do Flask pode ser lido pelo jogador.
partidas = {}
LIMITE_PARTIDAS = 1000


def nova_partida():
    partidas.pop(session.get("id"), None)
    if len(partidas) >= LIMITE_PARTIDAS:
        partidas.pop(next(iter(partidas)))
    session["id"] = secrets.token_hex(16)
    partidas[session["id"]] = JogoDaForca()
    return partidas[session["id"]]


def partida_atual():
    return partidas.get(session.get("id")) or nova_partida()


@app.get("/")
def index():
    return render_template("index.html", jogo=partida_atual(), max_erros=MAX_ERROS,
                           alfabeto=string.ascii_lowercase,
                           aviso=session.pop("aviso", ""))


@app.post("/jogar")
def jogar():
    session["aviso"] = partida_atual().jogar(request.form.get("letra", ""))
    return redirect(url_for("index"))


@app.post("/nova")
def nova():
    nova_partida()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
