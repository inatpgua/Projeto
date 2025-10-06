import tkinter as tk
import sqlite3

def consultar_aprendizes():
    janela = tk.Toplevel()
    janela.title("Consulta de Aprendizes")

    texto = tk.Text(janela, width=80, height=20)
    texto.pack()

    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.id, a.nome, a.codigo, e.nome, t.nome
        FROM aprendiz a
        LEFT JOIN empresa e ON a.empresa_id = e.id
        LEFT JOIN turma t ON a.turma_id = t.id
        ORDER BY a.nome
    """)
    aprendizes = cursor.fetchall()
    conn.close()

    for ap in aprendizes:
        texto.insert(tk.END, f"ID: {ap[0]} | Nome: {ap[1]} | Código: {ap[2]} | Empresa: {ap[3]} | Turma: {ap[4]}\n")
