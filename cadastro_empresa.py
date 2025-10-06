import tkinter as tk
from tkinter import messagebox
import sqlite3
import os

def cadastrar_empresa():
    subjanela = tk.Toplevel()
    subjanela.title("Cadastrar Empresa")
    subjanela.geometry("300x250")

    # Nome da empresa
    tk.Label(subjanela, text="Nome da Empresa").pack(pady=5)
    nome_entry = tk.Entry(subjanela)
    nome_entry.pack()

    # CNPJ
    tk.Label(subjanela, text="CNPJ").pack(pady=5)
    cnpj_entry = tk.Entry(subjanela)
    cnpj_entry.pack()

    # Situação
    tk.Label(subjanela, text="Situação").pack(pady=5)
    situacao_var = tk.StringVar(value="Ativo")
    situacao_menu = tk.OptionMenu(subjanela, situacao_var, "Ativo", "Inativo")
    situacao_menu.pack()

    def salvar():
        nome = nome_entry.get().strip()
        cnpj = cnpj_entry.get().strip()
        situacao = situacao_var.get()

        if not nome or not cnpj:
            messagebox.showerror("Erro", "Preencha todos os campos.")
            return

        try:
            os.makedirs("dados", exist_ok=True)
            conn = sqlite3.connect("dados/ponto.db")
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS empresa (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    cnpj TEXT NOT NULL,
                    situacao TEXT NOT NULL
                )
            """)
            cursor.execute("INSERT INTO empresa (nome, cnpj, situacao) VALUES (?, ?, ?)", (nome, cnpj, situacao))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Empresa cadastrada com sucesso.")
            subjanela.destroy()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar empresa:\n{e}")

    tk.Button(subjanela, text="Salvar", command=salvar).pack(pady=15)
# Janela principal para teste
janela = tk.Tk()
janela.title("Sistema de Cadastro")
janela.geometry("300x150")

tk.Button(janela, text="Cadastrar Empresa", command=cadastrar_empresa).pack(pady=40)


