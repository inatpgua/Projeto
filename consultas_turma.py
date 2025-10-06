import tkinter as tk
import sqlite3

def consultar_turmas():
    janela = tk.Toplevel()
    janela.title("Consulta de Turmas")

    texto = tk.Text(janela, width=60, height=20)
    texto.pack()

    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, situacao FROM turma ORDER BY nome")
    turmas = cursor.fetchall()
    conn.close()

    for turma in turmas:
        texto.insert(tk.END, f"ID: {turma[0]} | Nome: {turma[1]} | Situação: {turma[2]}\n")
