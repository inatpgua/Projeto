import tkinter as tk
from tkinter import messagebox
import sqlite3

def editar_empresa():
    janela = tk.Toplevel()
    janela.title("Editar Empresa")

    tk.Label(janela, text="ID da Empresa").pack()
    id_entry = tk.Entry(janela)
    id_entry.pack()

    tk.Label(janela, text="Novo Nome").pack()
    nome_entry = tk.Entry(janela)
    nome_entry.pack()

    tk.Label(janela, text="Nova Situação").pack()
    situacao_var = tk.StringVar(janela)
    situacao_var.set("Ativo")
    situacao_menu = tk.OptionMenu(janela, situacao_var, "Ativo", "Inativo")
    situacao_menu.pack()

    def atualizar():
        try:
            emp_id = int(id_entry.get())
            novo_nome = nome_entry.get().strip()
            nova_situacao = situacao_var.get()

            if not novo_nome:
                messagebox.showerror("Erro", "O nome não pode estar vazio.")
                return

            conn = sqlite3.connect("dados/ponto.db")
            cursor = conn.cursor()
            cursor.execute("UPDATE empresa SET nome = ?, situacao = ? WHERE id = ?", (novo_nome, nova_situacao, emp_id))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Empresa atualizada com sucesso.")
            janela.destroy()
        except ValueError:
            messagebox.showerror("Erro", "ID inválido.")

    tk.Button(janela, text="Atualizar", command=atualizar).pack(pady=10)
