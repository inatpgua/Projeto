import tkinter as tk
import sqlite3

def consultar_empresas():
    janela = tk.Toplevel()
    janela.title("Consulta de Empresas")

    texto = tk.Text(janela, width=60, height=20)
    texto.pack()

    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, situacao FROM empresa ORDER BY nome")
    empresas = cursor.fetchall()
    conn.close()

    for emp in empresas:
        texto.insert(tk.END, f"ID: {emp[0]} | Nome: {emp[1]} | Situação: {emp[2]}\n")
