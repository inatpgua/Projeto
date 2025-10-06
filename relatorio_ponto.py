import tkinter as tk
from tkinter import messagebox
import sqlite3

def formatar_data(data_str):
    if len(data_str) == 8 and data_str.isdigit():
        return f"{data_str[4:8]}-{data_str[2:4]}-{data_str[0:2]}"
    return None

def gerar_relatorio_empresa_turma():
    janela = tk.Toplevel()
    janela.title("Relatório por Empresa e Turma")

    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM empresa WHERE situacao = 'Ativo'")
    empresas = cursor.fetchall()
    cursor.execute("SELECT id, nome FROM turma WHERE situacao = 'Ativo)
