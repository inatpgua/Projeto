import tkinter as tk
from tkinter import messagebox
import sqlite3

def editar_registro():
    janela = tk.Toplevel()
    janela.title("Editar Registro")

    tk.Label(janela, text="ID do Registro").pack()
    id_entry = tk.Entry(janela)
    id_entry.pack()

    tk.Label(janela, text="Nova Data (DDMMAAAA)").pack()
    data_entry = tk.Entry(janela)
    data_entry.pack()

    tk.Label(janela, text="Nova Hora (HH:MM)").pack()
    hora_entry = tk.Entry(janela)
    hora_entry.pack()

    tk.Label(janela, text="Novo Tipo").pack()
    tipo_var = tk.StringVar(janela)
    tipo_var.set("Entrada")
    tipo_menu = tk.OptionMenu(janela, tipo_var, "Entrada", "Saída")
    tipo_menu.pack()

    tk.Label(janela, text="Justificativa").pack()
    justificativa_entry = tk.Entry(janela)
    justificativa_entry.pack()

    def formatar_data(data_str):
        if len(data_str) == 8 and data_str.isdigit():
            return f"{data_str[4:8]}-{data_str[2:4]}-{data_str[0:2]}"
        return None

    def atualizar():
        try:
            reg_id = int(id_entry.get())
            nova_data = formatar_data(data_entry.get().strip()) if data_entry.get().strip() else None
            nova_hora = hora_entry.get().strip() or None
            novo_tipo = tipo_var.get()
            justificativa = justificativa_entry.get().strip() or None

            conn = sqlite3.connect("dados/ponto.db")
            cursor = conn.cursor()
            campos = []
            valores = []

            if nova_data:
                campos.append("data = ?")
                valores.append(nova_data)
            if nova_hora:
                campos.append("hora = ?")
                valores.append(nova_hora)
            if novo_tipo:
                campos.append("tipo = ?")
                valores.append(novo_tipo)
            if justificativa:
                campos.append("justificativa = ?")
                valores.append(justificativa)

            if campos:
                valores.append(reg_id)
                cursor.execute(f"UPDATE registro SET {', '.join(campos)} WHERE id = ?", valores)
                conn.commit()
                messagebox.showinfo("Sucesso", "Registro atualizado com sucesso.")
                janela.destroy()
            else:
                messagebox.showwarning("Aviso", "Nenhum campo foi alterado.")
            conn.close()
        except ValueError:
            messagebox.showerror("Erro", "ID inválido.")

    tk.Button(janela, text="Atualizar", command=atualizar).pack(pady=10)
