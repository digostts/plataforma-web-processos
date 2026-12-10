"""Protótipo Flask para cadastro e acompanhamento de processos simples."""

import os
from flask import Flask, flash, redirect, render_template, request, url_for
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "chave-local-apenas-para-desenvolvimento")

STATUS_VALIDOS = ["Pendente", "Em andamento", "Concluído"]


def conectar_banco():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "plataforma_processos"),
    )


@app.route("/")
def inicio():
    processos = []
    erro = None
    conexao = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, titulo, descricao, responsavel, status, criado_em "
            "FROM processos ORDER BY criado_em DESC"
        )
        processos = cursor.fetchall()
        cursor.close()
    except Error as erro_banco:
        erro = str(erro_banco)
    finally:
        if conexao and conexao.is_connected():
            conexao.close()
    return render_template("index.html", processos=processos, erro=erro, status_validos=STATUS_VALIDOS)


@app.route("/novo", methods=["GET", "POST"])
def novo_processo():
    if request.method == "GET":
        return render_template("novo.html")

    titulo = request.form.get("titulo", "").strip()
    descricao = request.form.get("descricao", "").strip()
    responsavel = request.form.get("responsavel", "").strip()

    if not titulo:
        flash("Informe um título para o processo.", "erro")
        return redirect(url_for("novo_processo"))

    conexao = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO processos (titulo, descricao, responsavel, status) VALUES (%s, %s, %s, %s)",
            (titulo, descricao, responsavel, "Pendente"),
        )
        conexao.commit()
        cursor.close()
        flash("Processo cadastrado.", "sucesso")
    except Error as erro_banco:
        flash(f"Não foi possível salvar o processo: {erro_banco}", "erro")
    finally:
        if conexao and conexao.is_connected():
            conexao.close()
    return redirect(url_for("inicio"))


@app.route("/processo/<int:processo_id>/status", methods=["POST"])
def atualizar_status(processo_id):
    novo_status = request.form.get("status", "")
    if novo_status not in STATUS_VALIDOS:
        flash("Etapa informada não é válida.", "erro")
        return redirect(url_for("inicio"))

    conexao = None
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        cursor.execute(
            "UPDATE processos SET status = %s WHERE id = %s",
            (novo_status, processo_id),
        )
        conexao.commit()
        cursor.close()
        flash("Etapa atualizada.", "sucesso")
    except Error as erro_banco:
        flash(f"Não foi possível atualizar a etapa: {erro_banco}", "erro")
    finally:
        if conexao and conexao.is_connected():
            conexao.close()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)
