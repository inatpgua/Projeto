import tkinter as tk
from tkinter import messagebox
import sqlite3

def cadastrar_aprendiz():
    janela = tk.Toplevel()
    janela.title("Cadastrar Aprendiz")

    tk.Label(janela, text="Nome do Aprendiz").pack()
    nome_entry = tk.Entry(janela)
    nome_entry.pack()

    tk.Label(janela, text="Código").pack()
    codigo_entry = tk.Entry(janela)
    codigo_entry.pack()

    tk.Label(janela, text="ID da Empresa").pack()
    empresa_entry = tk.Entry(janela)
    empresa_entry.pack()

    tk.Label(janela, text="ID da Turma").pack()
    turma_entry = tk.Entry(janela)
    turma_entry.pack()

    def salvar():
        nome = nome_entry.get().strip()
        codigo = codigo_entry.get().strip()
        empresa_id = empresa_entry.get().strip()
        turma_id = turma_entry.get().strip()

        if not nome or not codigo or not empresa_id or not turma_id:
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos.")
            return

        try:
            conn = sqlite3.connect("dados/ponto.db")
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO aprendiz (nome, codigo, empresa_id, turma_id) VALUES (?, ?, ?, ?)",
                (nome, codigo, empresa_id, turma_id)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Aprendiz cadastrado com sucesso.")
            janela.destroy()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao cadastrar aprendiz:\n{e}")

    tk.Button(janela, text="Salvar", command=salvar).pack(pady=10)