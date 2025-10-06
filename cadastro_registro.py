import tkinter as tk
from tkinter import messagebox
import sqlite3
import datetime

def cadastrar_registro():
    janela = tk.Toplevel()
    janela.title("Cadastrar Registro Manual")

    tk.Label(janela, text="Código do Aprendiz").pack()
    codigo_entry = tk.Entry(janela)
    codigo_entry.pack()

    tk.Label(janela, text="Data (DDMMAAAA)").pack()
    data_entry = tk.Entry(janela)
    data_entry.pack()

    tk.Label(janela, text="Hora (HH:MM)").pack()
    hora_entry = tk.Entry(janela)
    hora_entry.pack()

    tk.Label(janela, text="Tipo").pack()
    tipo_var = tk.StringVar(janela)
    tipo_var.set("Entrada")
    tipo_menu = tk.OptionMenu(janela, tipo_var, "Entrada", "Saída")
    tipo_menu.pack()

    def formatar_data(data_str):
        if len(data_str) == 8 and data_str.isdigit():
            return f"{data_str[4:8]}-{data_str[2:4]}-{data_str[0:2]}"
        return None

    def salvar():
        codigo = codigo_entry.get().strip()
        data = formatar_data(data_entry.get().strip())
        hora = hora_entry.get().strip()
        tipo = tipo_var.get()

        if not codigo or not data or not hora:
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos corretamente.")
            return

        conn = sqlite3.connect("dados/ponto.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO registro (codigo, data, hora, tipo) VALUES (?, ?, ?, ?)",
                       (codigo, data, hora, tipo))
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", "Registro cadastrado com sucesso.")
        janela.destroy()

    tk.Button(janela, text="Salvar", command=salvar).pack(pady=10)
