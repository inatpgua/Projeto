import tkinter as tk
from tkinter import messagebox
import sqlite3

def editar_aprendiz():
    janela = tk.Toplevel()
    janela.title("Editar Aprendiz")

    tk.Label(janela, text="ID do Aprendiz").pack()
    id_entry = tk.Entry(janela)
    id_entry.pack()

    tk.Label(janela, text="Novo Nome").pack()
    nome_entry = tk.Entry(janela)
    nome_entry.pack()

    tk.Label(janela, text="Novo Código").pack()
    codigo_entry = tk.Entry(janela)
    codigo_entry.pack()

    tk.Label(janela, text="Nova Empresa ID").pack()
    empresa_entry = tk.Entry(janela)
    empresa_entry.pack()

    tk.Label(janela, text="Nova Turma ID").pack()
    turma_entry = tk.Entry(janela)
    turma_entry.pack()

    def atualizar():
        try:
            aprendiz_id = int(id_entry.get())
            nome = nome_entry.get().strip()
            codigo = codigo_entry.get().strip()
            empresa_id = empresa_entry.get().strip()
            turma_id = turma_entry.get().strip()

            if not nome or not codigo or not empresa_id or not turma_id:
                messagebox.showerror("Erro", "Todos os campos devem ser preenchidos.")
                return

            conn = sqlite3.connect("dados/ponto.db")
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE aprendiz SET nome = ?, codigo = ?, empresa_id = ?, turma_id = ?
                WHERE id = ?
            """, (nome, codigo, empresa_id, turma_id, aprendiz_id))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Aprendiz atualizado com sucesso.")
            janela.destroy()
        except ValueError:
            messagebox.showerror("Erro", "ID inválido.")

    tk.Button(janela, text="Atualizar", command=atualizar).pack(pady=10)
