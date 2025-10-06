import tkinter as tk
import sqlite3

def consultar_registros():
    janela = tk.Toplevel()
    janela.title("Consulta de Registros")

    texto = tk.Text(janela, width=80, height=20)
    texto.pack()

    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT r.id, a.nome, r.codigo, r.data, r.hora, r.tipo
        FROM registro r
        LEFT JOIN aprendiz a ON r.codigo = a.codigo
        ORDER BY r.data DESC, r.hora DESC
    """)
    registros = cursor.fetchall()
    conn.close()

    for reg in registros:
        texto.insert(tk.END, f"ID: {reg[0]} | Nome: {reg[1]} | Código: {reg[2]} | Data: {reg[3]} | Hora: {reg[4]} | Tipo: {reg[5]}\n")
